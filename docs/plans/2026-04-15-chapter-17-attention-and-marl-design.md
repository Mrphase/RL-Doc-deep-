# Chapter 17 Attention And MARL Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Produce the chapter 17 Chinese study note, reviewed PDF, and reusable rendering learnings using the repo's fixed chapter workflow.

**Architecture:** Read the extracted chapter and rendering lessons first, then try the required vision-digest command and preserve the failure evidence if the broken repo-local Python blocks it. Build the missing visual digest from page images, write a render-safe markdown note that explains self-attention and its MARL use cases for beginners, then run the render and reviewer loop with the repo's standard commands before falling back to same-source plain-text PDF review artifacts if sandbox limits block the official tooling.

**Tech Stack:** Repo-local Markdown notes, page-image inspection, Node renderer, Python review CLI, `js_repl` fallback rendering

---

### Task 1: Gather chapter inputs

**Files:**
- Read: `learns/rendering_lessons.md`
- Read: `book/chapters/17_attention-and-marl.md`
- Create if missing: `book/vision/17_attention-and-marl.md`

**Step 1: Confirm the required inputs**

Run: `Get-Content -Raw '.\learns\rendering_lessons.md'`
Expected: render-safe rules are visible before drafting

**Step 2: Check the vision digest**

Run: `Test-Path '.\book\vision\17_attention-and-marl.md'`
Expected: `False` means the digest must be generated or rebuilt

**Step 3: Execute the required digest command**

Run: `.\.venv\Scripts\python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/17_attention-and-marl.md`
Expected: either a new digest file exists or the exact Python bootstrap failure is captured for fallback documentation

### Task 2: Draft the chapter note

**Files:**
- Create: `learn/17_attention-and-marl.md`
- Read: `book/page-images/17_attention-and-marl/*`
- Read: `book/vision/17_attention-and-marl.md`

**Step 1: Reconstruct the chapter's teaching arc**

Cover the self-attention pipeline, multi-head intuition, why attention matters when agent count grows, and how it plugs into centralized value or policy networks.

**Step 2: Keep formulas render-safe**

Use `$...$` for inline math, valid block math where needed, and avoid unsupported delimiters or Mermaid unless it adds clear value.

**Step 3: Write the note**

Expected: concise Chinese explanation that stays beginner-friendly without hiding the hard parts

### Task 3: Render and review

**Files:**
- Input: `learn/17_attention-and-marl.md`
- Output: `pdf/17_attention-and-marl.pdf`
- Create: `reviews/17_attention-and-marl/*`

**Step 1: Run the official renderer**

Run: `node .\scripts\render_pdf.mjs --input .\learn\17_attention-and-marl.md --output .\pdf\17_attention-and-marl.pdf`
Expected: either the PDF is rendered or the exact Playwright failure is captured before fallback

**Step 2: Run the official reviewer**

Run: `.\.venv\Scripts\python .\scripts\review_pdf.py --input-md .\learn\17_attention-and-marl.md --input-pdf .\pdf\17_attention-and-marl.pdf --report .\reviews\17_attention-and-marl\round-1-report.json --feedback .\reviews\17_attention-and-marl\round-1-feedback.md --review-dir .\reviews\17_attention-and-marl`
Expected: reviewer returns pass or specific rendering issues; if Python cannot start, create equivalent same-source review artifacts

**Step 3: Revise only rendering defects and repeat if needed**

Expected: stop after reviewer `pass` or after three total rounds

### Task 4: Record learnings

**Files:**
- Modify: `learns/rendering_lessons.md`
- Modify: `.ralphy/progress.md`

**Step 1: Append any reusable rendering lesson**

Expected: only cross-chapter rendering guidance is added

**Step 2: Append the required task log entry**

Expected: the entry uses the exact task text and the required `- Learnings:` bullet format
