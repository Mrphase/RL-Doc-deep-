from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Iterable

import fitz
import yaml
from PIL import Image

TITLE_TRANSLATIONS = {
    "机器学习基础": "machine-learning-basics",
    "蒙特卡洛": "monte-carlo",
    "强化学习基本概念": "rl-core-concepts",
    "DQN 与 Q 学习": "dqn-and-q-learning",
    "SARSA 算法": "sarsa",
    "价值学习高级技巧": "advanced-value-learning",
    "策略梯度方法": "policy-gradient-methods",
    "带基线的策略梯度方法": "baseline-policy-gradient-methods",
    "策略学习高级技巧": "advanced-policy-learning",
    "连续控制": "continuous-control",
    "对状态的不完全观测": "partial-observability",
    "模仿学习": "imitation-learning",
    "并行计算": "parallel-computing",
    "多智能体系统": "multi-agent-systems",
    "合作关系设定下的多智能体强化学习": "cooperative-multi-agent-rl",
    "非合作关系设定下的多智能体强化学习": "competitive-multi-agent-rl",
    "注意力机制与多智能体强化学习": "attention-and-marl",
    "AlphaGo 与蒙特卡洛树搜索": "alphago-and-mcts",
    "现实世界中的应用": "real-world-applications",
    "贝尔曼方程": "bellman-equation",
}


def split_numbered_title(raw_title: str) -> tuple[str, str]:
    match = re.match(r"^\s*([0-9A-Za-z]+)\s+(.+?)\s*$", raw_title)
    if match:
        return match.group(1), match.group(2)
    return raw_title.strip(), raw_title.strip()


def slugify_title(raw_title: str) -> str:
    number, clean_title = split_numbered_title(raw_title)
    translated = TITLE_TRANSLATIONS.get(clean_title)
    if translated:
        return f"{number}_{translated}"

    ascii_title = re.sub(r"[^a-z0-9]+", "-", clean_title.lower()).strip("-")
    ascii_title = ascii_title or "chapter"
    return f"{number}_{ascii_title}"


def build_chapter_entries(
    toc: Iterable[list],
    page_count: int,
    source_pdf: Path,
) -> list[dict]:
    chapters: list[dict] = []
    current_part = ""

    for level, title, page in toc:
        if level == 1:
            current_part = str(title).strip()
            continue
        if level != 2:
            continue

        number, clean_title = split_numbered_title(str(title))
        slug = slugify_title(str(title))
        prefix = number.zfill(2) if number.isdigit() else number
        chapters.append(
            {
                "number": number,
                "title": clean_title,
                "part": current_part,
                "start_page": int(page),
                "end_page": int(page_count),
                "source_pdf": str(source_pdf).replace("\\", "/"),
                "source_file": f"book/chapters/{prefix}_{slug.split('_', 1)[1]}.md",
                "page_images_dir": f"book/page-images/{prefix}_{slug.split('_', 1)[1]}",
                "vision_file": f"book/vision/{prefix}_{slug.split('_', 1)[1]}.md",
            }
        )

    for index, chapter in enumerate(chapters[:-1]):
        chapter["end_page"] = chapters[index + 1]["start_page"] - 1

    return chapters


def normalize_page_text(text: str) -> str:
    text = text.replace("\x00", " ")
    text = text.replace("\u3000", " ")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def render_page_section(page_number: int, page_text: str, image_relative_path: str) -> str:
    return "\n".join(
        [
            f"### Page {page_number}",
            "",
            f"![Page {page_number}]({image_relative_path})",
            "",
            "- 如果下面 OCR 文本与页图冲突，以页图为准。",
            "",
            "#### OCR 文本",
            "",
            page_text.strip(),
            "",
        ]
    )


def export_page_image(page: fitz.Page, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    pixmap = page.get_pixmap(matrix=fitz.Matrix(2.0, 2.0), alpha=False)
    image = Image.frombytes("RGB", [pixmap.width, pixmap.height], pixmap.samples)
    image.save(output_path, format="JPEG", quality=92, optimize=True)


def write_chapter_markdown(doc: fitz.Document, chapter: dict, output_path: Path, repo_root: Path) -> None:
    page_images_dir = repo_root / chapter["page_images_dir"]
    lines = [
        f"# {chapter['number']} {chapter['title']}",
        "",
        f"- 所属部分：{chapter['part']}",
        f"- 原书页码：{chapter['start_page']}-{chapter['end_page']}",
        f"- 来源 PDF：{chapter['source_pdf']}",
        f"- 视觉补强文件：../vision/{Path(chapter['vision_file']).name}",
        "",
        "## 使用说明",
        "",
        "- 先看每页页图，再参考 OCR 文本。",
        "- 遇到公式、图、表、符号损坏时，以页图和视觉补强文件为准。",
        "",
        "## 原始页面与 OCR",
        "",
    ]

    for page_number in range(chapter["start_page"], chapter["end_page"] + 1):
        page = doc.load_page(page_number - 1)
        page_text = normalize_page_text(page.get_text("text"))
        image_path = page_images_dir / f"page-{page_number:03d}.jpg"
        export_page_image(page, image_path)
        relative_image = Path("..") / "page-images" / Path(chapter["page_images_dir"]).name / image_path.name
        lines.append(
            render_page_section(
                page_number,
                page_text or "_这一页未能稳定提取 OCR 文本，请优先阅读页图和视觉补强文件。_",
                relative_image.as_posix(),
            )
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")


def extract_book(
    input_pdf: Path,
    output_yaml: Path,
    chapters_dir: Path,
    toc_seed: Path | None = None,
) -> list[dict]:
    doc = fitz.open(input_pdf)
    repo_root = output_yaml.parent.parent.resolve()
    toc = doc.get_toc()
    if not toc and toc_seed:
        seed = yaml.safe_load(toc_seed.read_text(encoding="utf-8")) or {}
        toc = seed.get("toc", [])

    chapters = build_chapter_entries(toc, doc.page_count, input_pdf)
    output_yaml.parent.mkdir(parents=True, exist_ok=True)
    output_yaml.write_text(
        yaml.safe_dump({"chapters": chapters}, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )

    for chapter in chapters:
        write_chapter_markdown(
            doc,
            chapter,
            chapters_dir / Path(chapter["source_file"]).name,
            repo_root=repo_root,
        )

    return chapters


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--chapters-dir", required=True)
    parser.add_argument("--toc-seed")
    parser.add_argument("--skip-git-repo-check", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()

    extract_book(
        input_pdf=Path(args.input),
        output_yaml=Path(args.output),
        chapters_dir=Path(args.chapters_dir),
        toc_seed=Path(args.toc_seed) if args.toc_seed else None,
    )


if __name__ == "__main__":
    main()
