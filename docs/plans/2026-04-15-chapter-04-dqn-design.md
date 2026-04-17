# Chapter 04 DQN And Q-Learning Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Produce the chapter 04 Chinese study note, reviewed PDF, and reusable rendering learnings using the repo's fixed render-review workflow.

**Architecture:** Read the extracted chapter and rendering lessons first, fill the missing vision digest from page images, then write a beginner-friendly markdown note that keeps formulas render-safe. Render the note to PDF, run the reviewer, and only revise markdown or rendering defects until the reviewer passes or the loop reaches three rounds.

**Tech Stack:** Repo-local Markdown content, Python chapter/review scripts, Node PDF renderer

---

### Task 1: Gather chapter inputs

**Files:**
- Read: `learns/rendering_lessons.md`
- Read: `book/chapters/04_dqn-and-q-learning.md`
- Create if missing: `book/vision/04_dqn-and-q-learning.md`

**Step 1: Confirm the rendering lessons and chapter source are available**

Run: `Get-Content -Raw '.\learns\rendering_lessons.md'`
Expected: existing render-safe rules are visible

**Step 2: Confirm whether the vision digest exists**

Run: `Test-Path '.\book\vision\04_dqn-and-q-learning.md'`
Expected: `False` means generate it before drafting

**Step 3: Generate the missing digest if needed**

Run: `.\.venv\Scripts\python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/04_dqn-and-q-learning.md`
Expected: `book/vision/04_dqn-and-q-learning.md` is created

### Task 2: Draft the chapter note

**Files:**
- Create: `learn/04_dqn-and-q-learning.md`
- Read: `book/page-images/04_dqn-and-q-learning/*`
- Read: `book/vision/04_dqn-and-q-learning.md`

**Step 1: Extract the key teaching arc**

Focus on DQN as a value approximator, TD intuition, Q-learning updates, tabular Q-learning, and on-policy vs off-policy.

**Step 2: Keep formulas render-safe**

Use `$...$` for inline math and valid block math where needed. Avoid unsupported delimiters and raw Mermaid leakage.

**Step 3: Write the note**

Expected: concise Chinese explanation that stays beginner-friendly without hiding the hard ideas

### Task 3: Render and review

**Files:**
- Input: `learn/04_dqn-and-q-learning.md`
- Output: `pdf/04_dqn-and-q-learning.pdf`
- Create: `reviews/04_dqn-and-q-learning/*`

**Step 1: Render the PDF**

Run: `node .\scripts\render_pdf.mjs --input .\learn\04_dqn-and-q-learning.md --output .\pdf\04_dqn-and-q-learning.pdf`
Expected: PDF output exists

**Step 2: Run the reviewer**

Run: `.\.venv\Scripts\python .\scripts\review_pdf.py --input-md .\learn\04_dqn-and-q-learning.md --input-pdf .\pdf\04_dqn-and-q-learning.pdf --report .\reviews\04_dqn-and-q-learning\round-1.json --feedback .\reviews\04_dqn-and-q-learning\round-1.md --review-dir .\reviews\04_dqn-and-q-learning`
Expected: reviewer returns pass or concrete rendering issues

**Step 3: Revise only rendering defects and repeat if needed**

Expected: stop after reviewer `pass` or after three total rounds

### Task 4: Record reusable learnings

**Files:**
- Modify: `learns/rendering_lessons.md`
- Modify: `.ralphy/progress.md`

**Step 1: Append any new chapter-specific rendering lesson if one emerged**

Expected: only reusable lessons are added

**Step 2: Append the required task log entry**

Expected: entry uses the exact task text and `- Learnings:` bullet format requested by the user
