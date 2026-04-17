import sys

import scripts.chapter_vision_digest as chapter_vision_digest
from scripts.chapter_vision_digest import build_digest_prompt, choose_image_batches


def test_choose_image_batches_groups_pages_by_four():
    images = [f"page-{idx:03d}.jpg" for idx in range(11, 20)]

    assert choose_image_batches(images, batch_size=4) == [
        ["page-011.jpg", "page-012.jpg", "page-013.jpg", "page-014.jpg"],
        ["page-015.jpg", "page-016.jpg", "page-017.jpg", "page-018.jpg"],
        ["page-019.jpg"],
    ]


def test_build_digest_prompt_mentions_formula_and_figure_recovery():
    prompt = build_digest_prompt(
        chapter_title="第1章 机器学习基础",
        image_paths=["page-023.jpg", "page-024.jpg"],
        existing_text_path="book/chapters/01_machine-learning-basics.md",
    )

    assert "识别图片里的公式、图、表和关键符号" in prompt
    assert "book/chapters/01_machine-learning-basics.md" in prompt
    assert "page-023.jpg" in prompt
    assert "LaTeX" in prompt


def test_main_accepts_skip_git_repo_check_flag(monkeypatch, tmp_path):
    captured = {}

    def fake_generate_chapter_vision_digest(**kwargs):
        captured.update(kwargs)
        return tmp_path / "vision.md"

    monkeypatch.setattr(
        chapter_vision_digest,
        "generate_chapter_vision_digest",
        fake_generate_chapter_vision_digest,
    )
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "chapter_vision_digest.py",
            "--chapters",
            str(tmp_path / "chapters.yaml"),
            "--source-file",
            "book/chapters/01_machine-learning-basics.md",
            "--skip-git-repo-check",
        ],
    )

    chapter_vision_digest.main()

    assert captured["chapters_yaml"] == tmp_path / "chapters.yaml"
    assert captured["source_file"] == "book/chapters/01_machine-learning-basics.md"
