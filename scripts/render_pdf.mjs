import fs from "node:fs/promises";
import path from "node:path";

import { chromium } from "playwright";

import { findLocalChromiumExecutable, renderMarkdownToHtml } from "./render_support.mjs";

function parseArgs(argv) {
  const args = {};
  for (let index = 2; index < argv.length; index += 1) {
    const key = argv[index];
    if (key === "--skip-git-repo-check") {
      continue;
    }
    const value = argv[index + 1];
    if (!key?.startsWith("--") || value === undefined) {
      throw new Error("Usage: node scripts/render_pdf.mjs --input <md> --output <pdf>");
    }
    args[key.slice(2)] = value;
    index += 1;
  }
  if (!args.input || !args.output) {
    throw new Error("Both --input and --output are required.");
  }
  return args;
}

async function main() {
  const args = parseArgs(process.argv);
  const inputPath = path.resolve(args.input);
  const outputPath = path.resolve(args.output);
  const markdown = await fs.readFile(inputPath, "utf8");
  const html = await renderMarkdownToHtml(markdown, { title: path.basename(inputPath) });

  await fs.mkdir(path.dirname(outputPath), { recursive: true });

  const executablePath = findLocalChromiumExecutable(process.cwd());
  const browser = await chromium.launch({
    headless: true,
    ...(executablePath ? { executablePath } : {}),
  });
  try {
    const page = await browser.newPage();
    await page.setContent(html, { waitUntil: "load" });
    await page.addScriptTag({
      path: path.resolve("node_modules", "mermaid", "dist", "mermaid.min.js"),
    });
    await page.evaluate(async () => {
      if (!window.mermaid) {
        return;
      }
      window.mermaid.initialize({ startOnLoad: false, securityLevel: "loose" });
      const nodes = Array.from(document.querySelectorAll(".mermaid"));
      for (let index = 0; index < nodes.length; index += 1) {
        const node = nodes[index];
        const source = node.textContent || "";
        const { svg } = await window.mermaid.render(`mermaid-${index}`, source);
        node.innerHTML = svg;
      }
    });
    await page.emulateMedia({ media: "screen" });
    await page.pdf({
      path: outputPath,
      format: "A4",
      printBackground: true,
      margin: {
        top: "12mm",
        right: "10mm",
        bottom: "14mm",
        left: "10mm",
      },
    });
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error instanceof Error ? error.message : String(error));
  process.exitCode = 1;
});
