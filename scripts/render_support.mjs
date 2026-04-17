import fs from "node:fs";
import fsp from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";

import MarkdownIt from "markdown-it";
import texmath from "markdown-it-texmath";
import katex from "katex";

function escapeHtml(value) {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

function createMarkdownRenderer() {
  const md = new MarkdownIt({
    html: true,
    linkify: true,
    typographer: true,
  });

  md.use(texmath, {
    engine: katex,
    delimiters: "dollars",
    katexOptions: {
      throwOnError: false,
      strict: "ignore",
      output: "html",
    },
  });

  const defaultFence =
    md.renderer.rules.fence ||
    ((tokens, idx, options, env, self) => self.renderToken(tokens, idx, options));

  md.renderer.rules.fence = (tokens, idx, options, env, self) => {
    const token = tokens[idx];
    const info = (token.info || "").trim();
    if (info === "mermaid") {
      return `<div class="mermaid">${escapeHtml(token.content.trim())}</div>\n`;
    }
    return defaultFence(tokens, idx, options, env, self);
  };

  return md;
}

function resolveFileUrl(...segments) {
  return pathToFileURL(path.resolve(...segments)).href;
}

export async function renderMarkdownToHtml(markdown, { title = "RL-Doc-deep" } = {}) {
  const md = createMarkdownRenderer();
  const katexCss = await fsp.readFile(
    path.resolve("node_modules", "katex", "dist", "katex.min.css"),
    "utf8",
  );
  const bodyHtml = md.render(markdown);

  return `<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>${title}</title>
    <style>
      ${katexCss}
      :root {
        color-scheme: light;
      }
      body {
        margin: 0;
        font-family: "Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", "SimSun", sans-serif;
        color: #111827;
        background: #ffffff;
      }
      .page {
        max-width: 860px;
        margin: 0 auto;
        padding: 28px 40px 40px;
      }
      h1, h2, h3 {
        color: #0f172a;
        line-height: 1.25;
      }
      p, li, blockquote, td, th {
        font-size: 15px;
        line-height: 1.8;
      }
      pre, code {
        font-family: "Cascadia Code", "Consolas", monospace;
      }
      pre {
        white-space: pre-wrap;
        overflow-wrap: anywhere;
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 14px;
      }
      table {
        width: 100%;
        border-collapse: collapse;
        margin: 16px 0;
        table-layout: fixed;
      }
      th, td {
        border: 1px solid #cbd5e1;
        padding: 8px 10px;
        vertical-align: top;
        overflow-wrap: anywhere;
      }
      blockquote {
        margin: 16px 0;
        padding: 8px 16px;
        border-left: 4px solid #94a3b8;
        background: #f8fafc;
      }
      .katex-display {
        overflow-x: auto;
        overflow-y: hidden;
        padding: 6px 0;
      }
      .mermaid {
        text-align: center;
        margin: 20px 0;
      }
      @page {
        size: A4;
        margin: 14mm 12mm 16mm;
      }
    </style>
  </head>
  <body>
    <main class="page markdown-body">${bodyHtml}</main>
  </body>
</html>`;
}

export function findLocalChromiumExecutable(baseDir = process.cwd()) {
  const browsersRoot = path.join(
    baseDir,
    "node_modules",
    "playwright-core",
    ".local-browsers",
  );
  const candidates = [
    {
      folderPrefix: "chromium_headless_shell-",
      executable: path.join("chrome-headless-shell-win64", "chrome-headless-shell.exe"),
    },
    {
      folderPrefix: "chromium-",
      executable: path.join("chrome-win64", "chrome.exe"),
    },
  ];

  for (const candidate of candidates) {
    if (!fs.existsSync(browsersRoot)) {
      return null;
    }
    const match = fs
      .readdirSync(browsersRoot, { withFileTypes: true })
      .filter((entry) => entry.isDirectory() && entry.name.startsWith(candidate.folderPrefix))
      .sort((left, right) => right.name.localeCompare(left.name))[0];
    if (!match) {
      continue;
    }
    const executablePath = path.join(browsersRoot, match.name, candidate.executable);
    if (fs.existsSync(executablePath)) {
      return executablePath;
    }
  }

  return null;
}
