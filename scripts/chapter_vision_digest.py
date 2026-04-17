from __future__ import annotations

import argparse
import subprocess
import tempfile
import time
from datetime import datetime, timedelta
from pathlib import Path

import yaml

try:
    from scripts.review_pdf import parse_usage_limit_resume_at
except ModuleNotFoundError:
    from review_pdf import parse_usage_limit_resume_at


def choose_image_batches(image_paths: list[str], batch_size: int = 4) -> list[list[str]]:
    return [image_paths[index : index + batch_size] for index in range(0, len(image_paths), batch_size)]


def build_digest_prompt(chapter_title: str, image_paths: list[str], existing_text_path: str) -> str:
    joined_images = "\n".join(f"- {path}" for path in image_paths)
    return f"""你正在为《深度强化学习》的章节做视觉补强。

章节：{chapter_title}
现有 OCR 文本文件：{existing_text_path}
当前需要阅读的页图：
{joined_images}

任务目标：
1. 识别图片里的公式、图、表和关键符号。
2. 修复 OCR 中容易损坏的内容，尤其是数学公式、上下标、箭头、图中的节点标签。
3. 用简单中文解释图在表达什么，让后续总结 agent 能直接学会。

输出请使用 Markdown，按页组织，每页都尽量包含：
- `## Page N`
- `### 公式与符号修复`
- `### 图表在讲什么`
- `### 给总结 agent 的提醒`

要求：
- 公式尽量用有效的 LaTeX 表示。
- 如果一页没有图或公式，也要简短说明。
- 不要复述整页所有正文，只聚焦 OCR 最容易坏的部分。"""


def invoke_codex_markdown(
    prompt: str,
    images: list[Path],
    model: str,
    usage_limit_wait_hours: float,
    workdir: Path,
) -> str:
    with tempfile.TemporaryDirectory() as temp_dir:
        output_path = Path(temp_dir) / "digest.md"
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
            combined_output = "\n".join(part for part in [completed.stdout, completed.stderr] if part)
            if completed.returncode == 0 and output_path.exists():
                return output_path.read_text(encoding="utf-8").strip()

            resume_at = parse_usage_limit_resume_at(combined_output)
            if resume_at is None and "usage limit" in combined_output.lower():
                resume_at = datetime.now() + timedelta(hours=usage_limit_wait_hours)
            if resume_at is None:
                raise RuntimeError(combined_output.strip() or "Codex vision digest failed")

            wait_seconds = max((resume_at - datetime.now()).total_seconds() + 120, 5)
            time.sleep(wait_seconds)


def load_chapter_by_source(chapters_yaml: Path, source_file: str) -> dict:
    payload = yaml.safe_load(chapters_yaml.read_text(encoding="utf-8")) or {}
    for chapter in payload.get("chapters", []):
        if chapter.get("source_file") == source_file.replace("\\", "/"):
            return chapter
    raise KeyError(f"Chapter not found for source file: {source_file}")


def generate_chapter_vision_digest(
    chapters_yaml: Path,
    source_file: str,
    output_file: Path | None = None,
    model: str = "gpt-5.4-mini",
    usage_limit_wait_hours: float = 6.0,
) -> Path:
    chapter = load_chapter_by_source(chapters_yaml, source_file)
    repo_root = chapters_yaml.parent.parent.resolve()
    output_file = output_file or repo_root / Path(chapter["vision_file"])
    images_dir = repo_root / Path(chapter["page_images_dir"])
    image_paths = sorted(str(path) for path in images_dir.glob("page-*.jpg"))
    if not image_paths:
        raise FileNotFoundError(f"No page images found in {images_dir}")

    batches = choose_image_batches(image_paths)
    sections = [
        f"# {chapter['number']} {chapter['title']} 视觉补强",
        "",
        f"- 来源章节：`{chapter['source_file']}`",
        f"- 页图目录：`{chapter['page_images_dir']}`",
        "",
    ]

    for index, batch in enumerate(batches, start=1):
        sections.extend(
            [
                f"## Batch {index}",
                "",
                invoke_codex_markdown(
                    prompt=build_digest_prompt(
                        chapter_title=f"{chapter['number']} {chapter['title']}",
                        image_paths=batch,
                        existing_text_path=chapter["source_file"],
                    ),
                    images=[Path(path) for path in batch],
                    model=model,
                    usage_limit_wait_hours=usage_limit_wait_hours,
                    workdir=chapters_yaml.parent.parent.resolve(),
                ),
                "",
            ]
        )

    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text("\n".join(sections).strip() + "\n", encoding="utf-8")
    return output_file


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapters", required=True)
    parser.add_argument("--source-file", required=True)
    parser.add_argument("--output")
    parser.add_argument("--model", default="gpt-5.4-mini")
    parser.add_argument("--usage-limit-wait-hours", type=float, default=6.0)
    parser.add_argument("--skip-git-repo-check", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()

    generate_chapter_vision_digest(
        chapters_yaml=Path(args.chapters),
        source_file=args.source_file,
        output_file=Path(args.output) if args.output else None,
        model=args.model,
        usage_limit_wait_hours=args.usage_limit_wait_hours,
    )


if __name__ == "__main__":
    main()
