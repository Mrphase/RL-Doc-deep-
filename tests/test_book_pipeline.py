import sys
from pathlib import Path

import scripts.book_pipeline as book_pipeline
from scripts.book_pipeline import (
    build_chapter_entries,
    render_page_section,
    slugify_title,
)


def test_build_chapter_entries_assigns_parts_and_end_pages():
    toc = [
        [1, "第一部分 基础知识", 9],
        [2, "1 机器学习基础", 11],
        [2, "2 蒙特卡洛", 27],
        [1, "第二部分 价值学习", 57],
        [2, "3 强化学习基本概念", 59],
        [2, "A 贝尔曼方程", 311],
    ]

    chapters = build_chapter_entries(
        toc=toc,
        page_count=321,
        source_pdf=Path("inputs/book.pdf"),
    )

    assert [chapter["number"] for chapter in chapters] == ["1", "2", "3", "A"]
    assert [chapter["part"] for chapter in chapters] == [
        "第一部分 基础知识",
        "第一部分 基础知识",
        "第二部分 价值学习",
        "第二部分 价值学习",
    ]
    assert chapters[0]["start_page"] == 11
    assert chapters[0]["end_page"] == 26
    assert chapters[2]["end_page"] == 310
    assert chapters[3]["end_page"] == 321
    assert chapters[3]["source_file"] == "book/chapters/A_bellman-equation.md"
    assert chapters[0]["page_images_dir"] == "book/page-images/01_machine-learning-basics"
    assert chapters[0]["vision_file"] == "book/vision/01_machine-learning-basics.md"


def test_slugify_title_keeps_number_and_normalizes_bilingual_titles():
    assert slugify_title("10 连续控制") == "10_continuous-control"
    assert slugify_title("A 贝尔曼方程") == "A_bellman-equation"


def test_render_page_section_includes_image_reference_and_ocr_warning():
    section = render_page_section(
        page_number=23,
        page_text="反向传播的路径如图 1.12 所示。",
        image_relative_path="../page-images/01_machine-learning-basics/page-023.jpg",
    )

    assert "### Page 23" in section
    assert "![Page 23](../page-images/01_machine-learning-basics/page-023.jpg)" in section
    assert "如果下面 OCR 文本与页图冲突，以页图为准" in section
    assert "#### OCR 文本" in section


def test_main_accepts_skip_git_repo_check_flag(monkeypatch, tmp_path):
    captured = {}

    def fake_extract_book(**kwargs):
        captured.update(kwargs)
        return []

    monkeypatch.setattr(book_pipeline, "extract_book", fake_extract_book)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "book_pipeline.py",
            "--input",
            str(tmp_path / "book.pdf"),
            "--output",
            str(tmp_path / "chapters.yaml"),
            "--chapters-dir",
            str(tmp_path / "chapters"),
            "--skip-git-repo-check",
        ],
    )

    book_pipeline.main()

    assert captured["input_pdf"] == tmp_path / "book.pdf"
    assert captured["output_yaml"] == tmp_path / "chapters.yaml"
    assert captured["chapters_dir"] == tmp_path / "chapters"
