import sys

import scripts.build_prd as build_prd
from scripts.build_prd import build_tasks


def test_build_tasks_embeds_review_loop_and_paths():
    chapters = [
        {
            "number": "1",
            "title": "机器学习基础",
            "part": "第一部分 基础知识",
            "start_page": 11,
            "end_page": 26,
            "source_file": "book/chapters/01_machine-learning-basics.md",
            "vision_file": "book/vision/01_machine-learning-basics.md",
        }
    ]

    tasks = build_tasks(
        chapters=chapters,
        learn_dir="learn",
        pdf_dir="pdf",
        reviews_dir="reviews",
        lessons_path="learns/rendering_lessons.md",
    )

    assert len(tasks) == 1
    task = tasks[0]
    assert task["title"] == "整理第1章：机器学习基础"
    assert task["completed"] is False
    description = task["description"]
    assert "book/chapters/01_machine-learning-basics.md" in description
    assert "learn/01_machine-learning-basics.md" in description
    assert "pdf/01_machine-learning-basics.pdf" in description
    assert "reviews/01_machine-learning-basics" in description
    assert "book/vision/01_machine-learning-basics.md" in description
    assert "chapter_vision_digest.py" in description
    assert "最多 3 轮" in description
    assert "learns/rendering_lessons.md" in description
    assert "reviewer 最终返回 pass" in description


def test_main_accepts_skip_git_repo_check_flag(monkeypatch, tmp_path):
    chapters_file = tmp_path / "chapters.yaml"
    chapters_file.write_text("chapters: []\n", encoding="utf-8")

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "build_prd.py",
            "--chapters",
            str(chapters_file),
            "--output",
            str(tmp_path / "PRD.yaml"),
            "--learn-dir",
            str(tmp_path / "learn"),
            "--pdf-dir",
            str(tmp_path / "pdf"),
            "--reviews-dir",
            str(tmp_path / "reviews"),
            "--lessons",
            str(tmp_path / "learns" / "rendering_lessons.md"),
            "--skip-git-repo-check",
        ],
    )

    build_prd.main()

    assert (tmp_path / "PRD.yaml").exists()
