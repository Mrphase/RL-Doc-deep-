from __future__ import annotations

import argparse
from pathlib import Path

import yaml


def build_tasks(
    chapters: list[dict],
    learn_dir: str,
    pdf_dir: str,
    reviews_dir: str,
    lessons_path: str,
) -> list[dict]:
    tasks = []
    for chapter in chapters:
        number = chapter["number"]
        prefix = number.zfill(2) if str(number).isdigit() else str(number)
        source_stem = Path(chapter["source_file"]).stem
        output_md = f"{learn_dir}/{source_stem}.md"
        output_pdf = f"{pdf_dir}/{source_stem}.pdf"
        review_dir = f"{reviews_dir}/{source_stem}"
        chapter_label = f"第{number}章" if str(number).isdigit() else f"附录{number}"
        vision_file = chapter.get("vision_file", f"book/vision/{source_stem}.md")
        tasks.append(
            {
                "title": f"整理{chapter_label}：{chapter['title']}",
                "completed": False,
                "description": (
                    f"读取章节源文件 `{chapter['source_file']}`，并先阅读 `{lessons_path}`。\n"
                    f"先检查视觉补强文件 `{vision_file}` 是否存在；如果不存在，先运行 "
                    f"`python .\\scripts\\chapter_vision_digest.py --chapters .\\book\\chapters.yaml --source-file {chapter['source_file']}` 生成它。\n"
                    f"写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `{chapter.get('page_images_dir', '')}` 和 `{vision_file}`。\n"
                    f"输出简洁易懂、但不回避难点的中文总结到 `{output_md}`，再渲染成 `{output_pdf}`。\n"
                    f"审稿反馈目录为 `{review_dir}`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。\n"
                    f"只有当 reviewer 最终返回 pass 时，本章才算完成。\n"
                    f"把本章新增的通用渲染经验追加到 `{lessons_path}`。"
                ),
            }
        )
    return tasks


def ensure_seed_files(learn_dir: Path, pdf_dir: Path, reviews_dir: Path, lessons_path: Path) -> None:
    learn_dir.mkdir(parents=True, exist_ok=True)
    pdf_dir.mkdir(parents=True, exist_ok=True)
    reviews_dir.mkdir(parents=True, exist_ok=True)
    lessons_path.parent.mkdir(parents=True, exist_ok=True)
    Path("book/vision").mkdir(parents=True, exist_ok=True)
    if not lessons_path.exists():
        lessons_path.write_text(
            "# Rendering Lessons\n\n- 新章节开始前先读取这里，避免重复踩到同类 LaTeX / Mermaid / 排版错误。\n",
            encoding="utf-8",
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapters", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--learn-dir", required=True)
    parser.add_argument("--pdf-dir", required=True)
    parser.add_argument("--reviews-dir", required=True)
    parser.add_argument("--lessons", required=True)
    parser.add_argument("--skip-git-repo-check", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()

    payload = yaml.safe_load(Path(args.chapters).read_text(encoding="utf-8")) or {}
    chapters = payload.get("chapters", [])
    tasks = build_tasks(
        chapters=chapters,
        learn_dir=args.learn_dir.replace("\\", "/"),
        pdf_dir=args.pdf_dir.replace("\\", "/"),
        reviews_dir=args.reviews_dir.replace("\\", "/"),
        lessons_path=args.lessons.replace("\\", "/"),
    )

    ensure_seed_files(
        Path(args.learn_dir),
        Path(args.pdf_dir),
        Path(args.reviews_dir),
        Path(args.lessons),
    )
    Path(args.output).write_text(
        yaml.safe_dump({"tasks": tasks}, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
