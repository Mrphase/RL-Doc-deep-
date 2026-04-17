# Agent Instructions

## Project Overview

RL-Doc-deep turns the book 《深度强化学习》 into chapter-by-chapter Chinese study notes and reviewed PDFs. The repo already contains the extraction, rendering, and PDF-review tooling. Chapter tasks should focus on writing chapter summaries, running the render-review loop, and recording reusable rendering fixes.

## Required Chapter Workflow

1. Read `book/chapters/<slug>.md` for the source text.
2. Read `learns/rendering_lessons.md` before drafting.
3. If `book/vision/<slug>.md` does not exist, generate it with:
   - `.\.venv\Scripts\python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/<slug>.md`
4. When formulas, figures, tables, or symbols look damaged in OCR text, trust the page images and the vision digest first.
5. Write `learn/<slug>.md` in Chinese:
   - concise and teachable
   - friendly to readers weak in math
   - do not hide hard ideas
   - keep formulas and Mermaid syntax valid
6. Render the markdown to `pdf/<slug>.pdf` with:
   - `node .\scripts\render_pdf.mjs --input <md> --output <pdf>`
7. Review the PDF with:
   - `.\.venv\Scripts\python .\scripts\review_pdf.py --input-md <md> --input-pdf <pdf> --report <json> --feedback <md> --review-dir <dir>`
8. If reviewer returns `fail`, revise only the markdown/rendering issues and repeat.
9. Stop only when reviewer returns `pass` or after 3 review rounds.
10. Append new reusable rendering lessons to `learns/rendering_lessons.md`.

## Boundaries

- Never modify `.ralphy/config.yaml`, this file, `PRD.yaml`, `inputs/**`, `book/chapters/**`, `book/chapters.yaml`, `scripts/**`, `schemas/**`, `samples/**`, `.venv/**`, `node_modules/**`, or files outside `E:\Ecode\RL-Doc-deep`.
- `book/chapters/**` is extracted source material, not a target output.
- Repo tooling is fixed; chapter tasks should only touch `book/vision/**`, `learn/**`, `pdf/**`, `reviews/**`, `learns/rendering_lessons.md`, `.ralphy/progress.txt`, and `.ralphy/progress.md`.

## Review Focus

Reviewer agents only check rendering correctness:
- raw LaTeX or Mermaid leaking into the PDF
- broken formulas
- tofu or missing Chinese glyphs
- clipped tables, code blocks, lists, or diagrams
- obvious page overflow

## Testing Notes

- Python tests: `.\.venv\Scripts\python -m pytest tests\test_book_pipeline.py tests\test_build_prd.py tests\test_review_pdf.py`
- Node tests: `node --test tests\render_pdf.test.mjs`
- Render smoke test: `node .\scripts\render_pdf.mjs --input .\samples\render_smoke.md --output .\samples\render_smoke.pdf`
