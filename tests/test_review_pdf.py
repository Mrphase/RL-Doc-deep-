import sys

import scripts.review_pdf as review_pdf_module
from scripts.review_pdf import (
    aggregate_review_results,
    choose_page_batches,
    parse_usage_limit_resume_at,
    render_feedback_markdown,
)


def test_parse_usage_limit_resume_at_supports_absolute_and_clock_only_messages():
    absolute = (
        "You've hit your usage limit. Upgrade to Pro or try again at "
        "Feb 23rd, 2026 9:01 PM."
    )
    clock_only = (
        "You've hit your usage limit. To get more access now, send a request to "
        "your admin or try again at 2:57 PM."
    )

    assert parse_usage_limit_resume_at(absolute) is not None
    assert parse_usage_limit_resume_at(clock_only) is not None


def test_choose_page_batches_uses_single_batch_when_pdf_is_short():
    assert choose_page_batches(["p1.png", "p2.png", "p3.png"], single_run_limit=8, batch_size=6) == [
        ["p1.png", "p2.png", "p3.png"]
    ]


def test_choose_page_batches_splits_longer_documents_into_sixes():
    assert choose_page_batches(
        [f"p{i}.png" for i in range(1, 11)],
        single_run_limit=8,
        batch_size=6,
    ) == [
        [f"p{i}.png" for i in range(1, 7)],
        [f"p{i}.png" for i in range(7, 11)],
    ]


def test_aggregate_review_results_fails_if_any_batch_fails():
    aggregated = aggregate_review_results(
        [
            {"status": "pass", "issues": [], "lessons": ["保留 KaTeX 块公式空行。"]},
            {
                "status": "fail",
                "issues": [
                    {
                        "page": 2,
                        "category": "latex",
                        "severity": "blocking",
                        "evidence": "出现裸露公式",
                        "suggested_fix": "改为 $$...$$",
                    }
                ],
                "lessons": ["Mermaid 代码块前后保留空行。"],
            },
        ]
    )

    assert aggregated["status"] == "fail"
    assert len(aggregated["issues"]) == 1
    assert aggregated["lessons"] == [
        "保留 KaTeX 块公式空行。",
        "Mermaid 代码块前后保留空行。",
    ]


def test_render_feedback_markdown_lists_issues_and_lessons():
    markdown = render_feedback_markdown(
        chapter_slug="01_machine-learning-basics",
        round_number=2,
        result={
            "status": "fail",
            "summary": "第 2 页公式未渲染。",
            "issues": [
                {
                    "page": 2,
                    "category": "latex",
                    "severity": "blocking",
                    "evidence": "显示了原始 $x$",
                    "suggested_fix": "使用正确的数学围栏",
                }
            ],
            "lessons": ["行内公式不要跨行。"],
        },
    )

    assert "# 01_machine-learning-basics Round 2" in markdown
    assert "第 2 页公式未渲染。" in markdown
    assert "显示了原始 $x$" in markdown
    assert "行内公式不要跨行。" in markdown


def test_main_accepts_skip_git_repo_check_flag(monkeypatch, tmp_path):
    captured = {}

    def fake_review_pdf(**kwargs):
        captured.update(kwargs)
        return {"status": "pass", "summary": "", "issues": [], "lessons": []}

    monkeypatch.setattr(review_pdf_module, "review_pdf", fake_review_pdf)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "review_pdf.py",
            "--input-md",
            str(tmp_path / "chapter.md"),
            "--input-pdf",
            str(tmp_path / "chapter.pdf"),
            "--report",
            str(tmp_path / "report.json"),
            "--feedback",
            str(tmp_path / "feedback.md"),
            "--review-dir",
            str(tmp_path / "review"),
            "--skip-git-repo-check",
        ],
    )

    review_pdf_module.main()

    assert captured["input_md"] == tmp_path / "chapter.md"
    assert captured["input_pdf"] == tmp_path / "chapter.pdf"
    assert captured["review_dir"] == tmp_path / "review"
