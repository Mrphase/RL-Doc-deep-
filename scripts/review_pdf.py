from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
import time
from datetime import datetime, timedelta
from pathlib import Path

import fitz


def parse_usage_limit_resume_at(message: str, now: datetime | None = None) -> datetime | None:
    now = now or datetime.now()
    normalized = message.replace("’", "'")

    absolute_match = re.search(
        r"try again at ([A-Z][a-z]{2} \d{1,2}(?:st|nd|rd|th)?, \d{4} \d{1,2}:\d{2} [AP]M)",
        normalized,
    )
    if absolute_match:
        cleaned = re.sub(r"(\d)(st|nd|rd|th)", r"\1", absolute_match.group(1))
        return datetime.strptime(cleaned, "%b %d, %Y %I:%M %p")

    clock_match = re.search(r"try again at (\d{1,2}:\d{2} [AP]M)", normalized)
    if clock_match:
        candidate = datetime.strptime(clock_match.group(1), "%I:%M %p").replace(
            year=now.year,
            month=now.month,
            day=now.day,
        )
        if candidate <= now:
            candidate += timedelta(days=1)
        return candidate

    return None


def choose_page_batches(page_images: list[str], single_run_limit: int = 8, batch_size: int = 6) -> list[list[str]]:
    if len(page_images) <= single_run_limit:
        return [page_images]
    return [page_images[index : index + batch_size] for index in range(0, len(page_images), batch_size)]


def aggregate_review_results(results: list[dict]) -> dict:
    status = "pass" if all(item.get("status") == "pass" for item in results) else "fail"
    issues: list[dict] = []
    lessons: list[str] = []
    seen_lessons: set[str] = set()
    summaries = []

    for result in results:
        summaries.append(result.get("summary", "").strip())
        issues.extend(result.get("issues", []))
        for lesson in result.get("lessons", []):
            if lesson and lesson not in seen_lessons:
                seen_lessons.add(lesson)
                lessons.append(lesson)

    summary = "\n".join(item for item in summaries if item).strip()
    return {"status": status, "summary": summary, "issues": issues, "lessons": lessons}


def render_feedback_markdown(chapter_slug: str, round_number: int, result: dict) -> str:
    lines = [
        f"# {chapter_slug} Round {round_number}",
        "",
        f"- Status: {result.get('status', 'unknown')}",
        "",
        "## Summary",
        "",
        result.get("summary", "").strip() or "_No summary provided._",
        "",
        "## Issues",
        "",
    ]

    issues = result.get("issues", [])
    if not issues:
        lines.append("- None")
    else:
        for issue in issues:
            lines.append(
                f"- Page {issue.get('page')}: [{issue.get('severity')}/{issue.get('category')}] "
                f"{issue.get('evidence')} -> {issue.get('suggested_fix')}"
            )

    lines.extend(["", "## Lessons", ""])
    lessons = result.get("lessons", [])
    if not lessons:
        lines.append("- None")
    else:
        for lesson in lessons:
            lines.append(f"- {lesson}")

    lines.append("")
    return "\n".join(lines)


def infer_round_number(path: Path) -> int:
    match = re.search(r"round[-_](\d+)", path.stem)
    return int(match.group(1)) if match else 1


def pdf_to_images(pdf_path: Path, output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(pdf_path)
    images = []
    for index in range(doc.page_count):
        page = doc.load_page(index)
        pixmap = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
        image_path = output_dir / f"page-{index + 1:03d}.png"
        pixmap.save(image_path)
        images.append(image_path)
    return images


def build_reviewer_prompt(input_md: Path, batch_index: int, batch_count: int, lessons_path: Path) -> str:
    return f"""请只做 PDF 渲染审稿，不评价内容观点。

你将看到由 `{input_md.as_posix()}` 渲染出的 PDF 页图。
当前批次：{batch_index}/{batch_count}。
开始前先参考 `{lessons_path.as_posix()}` 中已记录的渲染经验（如果文件存在）。

只报告渲染问题：
- 裸露的 LaTeX / Mermaid 源码
- 公式不可读或换行断裂
- 中文字体 tofu
- 表格、代码块、列表、流程图裁切或溢出
- 明显分页错误

请输出 JSON，字段必须为：
- status: "pass" 或 "fail"
- summary: 字符串
- issues: 数组，每项包含 page, category, severity, evidence, suggested_fix
- lessons: 数组，写可复用的修复经验

如果没有阻塞问题，status 必须为 pass，issues 返回 []。"""


def invoke_codex_review(
    prompt: str,
    images: list[Path],
    model: str,
    schema_path: Path,
    usage_limit_wait_hours: float,
    workdir: Path,
) -> dict:
    with tempfile.TemporaryDirectory() as temp_dir:
        output_path = Path(temp_dir) / "review.json"

        command = [
            "cmd",
            "/c",
            "codex",
            "exec",
            "--skip-git-repo-check",
            "--ephemeral",
            "-C",
            str(workdir),
            "-m",
            model,
            "-s",
            "read-only",
            "--color",
            "never",
            "--output-schema",
            str(schema_path),
            "-o",
            str(output_path),
        ]
        for image in images:
            command.extend(["-i", str(image)])
        command.append("-")

        while True:
            completed = subprocess.run(
                command,
                input=prompt,
                text=True,
                encoding="utf-8",
                capture_output=True,
                check=False,
            )
            combined_output = "\n".join(
                piece for piece in [completed.stdout, completed.stderr] if piece
            )
            if completed.returncode == 0 and output_path.exists():
                return json.loads(output_path.read_text(encoding="utf-8"))

            resume_at = parse_usage_limit_resume_at(combined_output)
            if resume_at is None and "usage limit" in combined_output.lower():
                resume_at = datetime.now() + timedelta(hours=usage_limit_wait_hours)
            if resume_at is None:
                raise RuntimeError(combined_output.strip() or "Codex review failed")

            wait_seconds = max((resume_at - datetime.now()).total_seconds() + 120, 5)
            time.sleep(wait_seconds)


def review_pdf(
    input_md: Path,
    input_pdf: Path,
    report_path: Path,
    feedback_path: Path,
    review_dir: Path,
    model: str,
    usage_limit_wait_hours: float,
    schema_path: Path,
    lessons_path: Path,
) -> dict:
    pages_dir = review_dir / "pages"
    page_images = pdf_to_images(input_pdf, pages_dir)
    batches = choose_page_batches([str(path) for path in page_images])
    batch_results = []

    for index, batch in enumerate(batches, start=1):
        result = invoke_codex_review(
            prompt=build_reviewer_prompt(input_md, index, len(batches), lessons_path),
            images=[Path(path) for path in batch],
            model=model,
            schema_path=schema_path,
            usage_limit_wait_hours=usage_limit_wait_hours,
            workdir=input_md.parent.resolve(),
        )
        batch_results.append(result)

    aggregated = aggregate_review_results(batch_results)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    feedback_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(
        json.dumps(aggregated, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    feedback_path.write_text(
        render_feedback_markdown(input_md.stem, infer_round_number(feedback_path), aggregated),
        encoding="utf-8",
    )
    return aggregated


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-md", required=True)
    parser.add_argument("--input-pdf", required=True)
    parser.add_argument("--report", required=True)
    parser.add_argument("--feedback", required=True)
    parser.add_argument("--review-dir", required=True)
    parser.add_argument("--model", default="gpt-5.4-mini")
    parser.add_argument("--usage-limit-wait-hours", type=float, default=6.0)
    parser.add_argument("--schema", default="schemas/review-report.schema.json")
    parser.add_argument("--lessons", default="learns/rendering_lessons.md")
    parser.add_argument("--skip-git-repo-check", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()

    review_pdf(
        input_md=Path(args.input_md),
        input_pdf=Path(args.input_pdf),
        report_path=Path(args.report),
        feedback_path=Path(args.feedback),
        review_dir=Path(args.review_dir),
        model=args.model,
        usage_limit_wait_hours=args.usage_limit_wait_hours,
        schema_path=Path(args.schema),
        lessons_path=Path(args.lessons),
    )


if __name__ == "__main__":
    main()
