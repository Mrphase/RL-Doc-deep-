import fs from "node:fs/promises";
import path from "node:path";
import vm from "node:vm";
import test from "node:test";
import assert from "node:assert/strict";

import {
  findLocalChromiumExecutable,
  renderMarkdownToHtml,
} from "../scripts/render_support.mjs";

async function loadParseArgs() {
  const source = await fs.readFile(path.resolve("scripts", "render_pdf.mjs"), "utf8");
  const beforeMain = source.split("\nasync function main()")[0];
  const parseArgsSource = beforeMain.slice(beforeMain.indexOf("function parseArgs"));

  return vm.runInNewContext(`${parseArgsSource}\nparseArgs;`);
}

test("renderMarkdownToHtml embeds katex and mermaid friendly markup", async () => {
  const html = await renderMarkdownToHtml(`# 标题

行内公式 $a+b$。

$$
J(\\theta)=\\mathbb{E}[R]
$$

\`\`\`mermaid
flowchart TD
  A[开始] --> B[结束]
\`\`\`
`);

  assert.match(html, /katex/);
  assert.match(html, /class="mermaid"/);
  assert.match(html, /flowchart TD/);
  assert.match(html, /Microsoft YaHei/);
});

test("findLocalChromiumExecutable prefers the repo-local Playwright browser", () => {
  const executable = findLocalChromiumExecutable(process.cwd());

  assert.ok(executable);
  assert.match(executable, /playwright-core/);
});

test("render_pdf CLI accepts --skip-git-repo-check", async () => {
  const parseArgs = await loadParseArgs();
  const parsed = parseArgs([
    "node",
    "scripts/render_pdf.mjs",
    "--skip-git-repo-check",
    "--input",
    "samples/render_smoke.md",
    "--output",
    "samples/render_smoke.pdf",
  ]);

  assert.deepEqual(
    { ...parsed },
    {
      input: "samples/render_smoke.md",
      output: "samples/render_smoke.pdf",
    },
  );
});
