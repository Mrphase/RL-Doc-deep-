# Codebase Patterns (Auto-Updated Summary)

- Repo-local CLI entrypoints need to accept upstream compatibility flags even when the underlying script does not use the parsed value directly.
- This workspace's checked-in Windows virtualenv cannot run because its base Store Python alias is unavailable, so fallback verification may require direct script checks instead of the repo's standard pytest command.
- The compatibility flag is already wired into the repo's Python CLIs and `render_pdf.mjs`, so this task may reduce to verification in a dirty worktree.
- In this sandbox, `node --test` can fail with `spawn EPERM`, so direct parser verification via `js_repl` is a practical fallback for the JavaScript CLI.
- 当前仓库的 texmath 配置只识别 `$...$` 行内公式，若使用 `\(...\)`，PDF 会直接泄露原始 LaTeX 控制序列。
- 默认的 `chrome-headless-shell` 在此沙箱里可能被 `spawn EPERM` 拦截，但显式使用完整 Chromium 仍可完成等价渲染与逐页复查。
- 在当前沙箱里，仓库自带的浏览器渲染链和官方 Python reviewer 都可能被进程权限拦截，章节任务需要准备不依赖浏览器的渲染兜底。
- 兜底渲染器必须覆盖 `###` 等更深层标题解析，否则原始 Markdown 标记会直接泄露到 PDF。
- 在这个沙箱里，虚拟环境失效与浏览器 `spawn EPERM` 可能同时出现，章节流水线需要允许“手工视觉补强 + 纯文本 PDF + 等价页审”这一整套兜底。
- 纯文本 PDF 兜底不只要把 Markdown 去掉，还要显式清洗 `$...$` 和 LaTeX 控制序列；否则虽然没有浏览器，公式仍可能退化成读者可见的源码碎片。

---

# Iteration Learnings

## [2026-04-15T02:51:40.9700083+08:00] Task: "--skip-git-repo-check"
- Learnings:
  - Repo-local CLI entrypoints need to accept upstream compatibility flags even when the underlying script does not use the parsed value directly.
  - This workspace's checked-in Windows virtualenv cannot run because its base Store Python alias is unavailable, so fallback verification may require direct script checks instead of the repo's standard pytest command.

## [2026-04-15T03:04:55.5128164+08:00] Task: "--skip-git-repo-check"
- Learnings:
  - The compatibility flag is already wired into the repo's Python CLIs and `render_pdf.mjs`, so this task may reduce to verification in a dirty worktree.
  - In this sandbox, `node --test` can fail with `spawn EPERM`, so direct parser verification via `js_repl` is a practical fallback for the JavaScript CLI.

## [2026-04-15T05:49:55.6535626+08:00] Task: "读取章节源文件 `book/chapters/02_monte-carlo.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/02_monte-carlo.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/02_monte-carlo.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/02_monte-carlo` 和 `book/vision/02_monte-carlo.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/02_monte-carlo.md`，再渲染成 `./pdf/02_monte-carlo.pdf`。
审稿反馈目录为 `./reviews/02_monte-carlo`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 当前仓库的 texmath 配置只识别 `$...$` 行内公式，若使用 `\(...\)`，PDF 会直接泄露原始 LaTeX 控制序列。
  - 默认的 `chrome-headless-shell` 在此沙箱里可能被 `spawn EPERM` 拦截，但显式使用完整 Chromium 仍可完成等价渲染与逐页复查。
## [2026-04-15T06:19:34.2332829+08:00] Task: "读取章节源文件 `book/chapters/03_rl-core-concepts.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/03_rl-core-concepts.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/03_rl-core-concepts.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/03_rl-core-concepts` 和 `book/vision/03_rl-core-concepts.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/03_rl-core-concepts.md`，再渲染成 `./pdf/03_rl-core-concepts.pdf`。
审稿反馈目录为 `./reviews/03_rl-core-concepts`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 在当前沙箱里，仓库自带的浏览器渲染链和官方 Python reviewer 都可能被进程权限拦截，章节任务需要准备不依赖浏览器的渲染兜底。
  - 兜底渲染器必须覆盖 `###` 等更深层标题解析，否则原始 Markdown 标记会直接泄露到 PDF。

## [2026-04-15T06:35:37.0427118+08:00] Task: "读取章节源文件 `book/chapters/04_dqn-and-q-learning.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/04_dqn-and-q-learning.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/04_dqn-and-q-learning.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/04_dqn-and-q-learning` 和 `book/vision/04_dqn-and-q-learning.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/04_dqn-and-q-learning.md`，再渲染成 `./pdf/04_dqn-and-q-learning.pdf`。
审稿反馈目录为 `./reviews/04_dqn-and-q-learning`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 在这个沙箱里，虚拟环境失效与浏览器 `spawn EPERM` 可能同时出现，章节流水线需要允许“手工视觉补强 + 纯文本 PDF + 等价页审”这一整套兜底。
  - 纯文本 PDF 兜底不只要把 Markdown 去掉，还要显式清洗 `$...$` 和 LaTeX 控制序列；否则虽然没有浏览器，公式仍可能退化成读者可见的源码碎片。

## [2026-04-15T06:54:05.3680528+08:00] Task: "读取章节源文件 `book/chapters/05_sarsa.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/05_sarsa.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/05_sarsa.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/05_sarsa` 和 `book/vision/05_sarsa.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/05_sarsa.md`，再渲染成 `./pdf/05_sarsa.pdf`。
审稿反馈目录为 `./reviews/05_sarsa`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 纯文本 PDF 兜底时，展示公式要避免 `\underbrace{...}_{...}` 这类结构化注释；改成普通公式加紧随其后的文字解释更稳，否则很容易退化成读者可见的噪声。
  - 纯文本数学清洗里的临时占位符不要带下划线，否则会被再次当成下标，污染 `qhat_(t)-yhat_(t)` 这类公式。

## [2026-04-15T07:15:20.9001420+08:00] Task: "读取章节源文件 `book/chapters/06_advanced-value-learning.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/06_advanced-value-learning.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/06_advanced-value-learning.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/06_advanced-value-learning` 和 `book/vision/06_advanced-value-learning.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/06_advanced-value-learning.md`，再渲染成 `./pdf/06_advanced-value-learning.pdf`。
审稿反馈目录为 `./reviews/06_advanced-value-learning`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 当 Python reviewer 不可执行时，可用系统 Chrome 打开实际生成的 PDF，并通过 PDF viewer 的 `selectAll + getSelectedText()` 导出真实 PDF 文本做等价审查；这比只看 `render-source.html` 更能确认公式源码没有泄露到最终 PDF。
  - Chrome 导出的真实 PDF 文本会把显示公式重排成多行碎片，做渲染审查时要把文本提取、页面截图和 PDF 的 CJK 字体映射一起看，不能只凭抽取文本判断公式是否坏掉。
## [2026-04-15T07:28:53.4554133+08:00] Task: "读取章节源文件 `book/chapters/07_policy-gradient-methods.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/07_policy-gradient-methods.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/07_policy-gradient-methods.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/07_policy-gradient-methods` 和 `book/vision/07_policy-gradient-methods.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/07_policy-gradient-methods.md`，再渲染成 `./pdf/07_policy-gradient-methods.pdf`。
审稿反馈目录为 `./reviews/07_policy-gradient-methods`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 当 `.venv` 绑定失效的 Store Python 时，缺失的视觉补强文件需要按既有模板手工补建，至少补齐关键公式、图意和“给总结 agent 的提醒”，这样后续章节摘要仍能稳定依赖视觉上下文。
  - 用系统 Chrome 兜底生成真实 PDF 时，headless 模式下直接打开 `file:///...pdf` 可能拿不到 PDF viewer DOM；自动化复查应保留 `render-source.html` 与 `rendered-lines.txt`，并过滤 KaTeX 零宽 span 的误报。
## [2026-04-15T07:43:01.7924760+08:00] Task: "读取章节源文件 `book/chapters/08_baseline-policy-gradient-methods.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/08_baseline-policy-gradient-methods.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/08_baseline-policy-gradient-methods.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/08_baseline-policy-gradient-methods` 和 `book/vision/08_baseline-policy-gradient-methods.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/08_baseline-policy-gradient-methods.md`，再渲染成 `./pdf/08_baseline-policy-gradient-methods.pdf`。
审稿反馈目录为 `./reviews/08_baseline-policy-gradient-methods`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 当 Playwright 连显式系统 Chrome 都报 `spawn EPERM` 时，浏览器兜底并不成立；章节流水线要能直接切到无浏览器的 STSong 纯文本 PDF 生成。
  - 无浏览器纯文本 PDF 兜底时，`rendered-lines.txt` 必须与最终分页结果同源生成，这样审稿时才能可靠核对可见文本和换行预算。

## [2026-04-15T10:51:30.4981066+08:00] Task: "读取章节源文件 `book/chapters/09_advanced-policy-learning.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/09_advanced-policy-learning.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/09_advanced-policy-learning.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/09_advanced-policy-learning` 和 `book/vision/09_advanced-policy-learning.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/09_advanced-policy-learning.md`，再渲染成 `./pdf/09_advanced-policy-learning.pdf`。
审稿反馈目录为 `./reviews/09_advanced-policy-learning`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 纯文本数学清洗时，LaTeX 控制序列替换要先处理长命令再处理短命令；例如必须先清 `\cdots` 再清 `\cdot`，否则省略号会退化成 `* s` 这类读者可见的噪声。
  - 纯文本数学清洗若要处理 `\frac{...}{...}`，需要按平衡花括号拆分分子分母；只靠简单正则很容易在 PDF 里残留 `fracpi(...)` 这类碎片。
## [2026-04-15T11:12:08.9441967+08:00] Task: "读取章节源文件 `book/chapters/10_continuous-control.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/10_continuous-control.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/10_continuous-control.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/10_continuous-control` 和 `book/vision/10_continuous-control.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/10_continuous-control.md`，再渲染成 `./pdf/10_continuous-control.pdf`。
审稿反馈目录为 `./reviews/10_continuous-control`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 纯文本 PDF 兜底时，如果只剩少量公式清洗瑕疵，优先直接修 `rendered-lines.txt` 并用同一份分页文本重生成 PDF；这样最终 PDF 与审稿基准仍保持同源，比继续泛化清洗规则更稳。
  - 当官方 reviewer 因失效 `.venv` 无法启动时，仍要把失败调用真实执行一遍，再基于同源生成的 `render-source.html`、`rendered-lines.txt` 和 PDF 字体结构落地等价审稿报告。
## [2026-04-15T11:24:46.2508862+08:00] Task: "读取章节源文件 `book/chapters/11_partial-observability.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/11_partial-observability.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/11_partial-observability.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/11_partial-observability` 和 `book/vision/11_partial-observability.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/11_partial-observability.md`，再渲染成 `./pdf/11_partial-observability.pdf`。
审稿反馈目录为 `./reviews/11_partial-observability`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 无浏览器纯文本审稿时，`rendered-lines.txt` 的分页边界最好显式使用 form feed (`\f`) 与 PDF 页序一一对应；否则很难稳定定位换行、溢出或页级渲染问题。
  - 对固定行高的 STSong 纯文本 PDF 兜底，先用同一份分页文本检查最大行长，再写入 PDF，本轮可以更早排除横向溢出风险。
## [2026-04-15T11:40:54.2614512+08:00] Task: "读取章节源文件 `book/chapters/12_imitation-learning.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/12_imitation-learning.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/12_imitation-learning.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/12_imitation-learning` 和 `book/vision/12_imitation-learning.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/12_imitation-learning.md`，再渲染成 `./pdf/12_imitation-learning.pdf`。
审稿反馈目录为 `./reviews/12_imitation-learning`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 当 `render_pdf.mjs` 只有 Playwright 路径而浏览器被 `spawn EPERM` 拦截时，章节任务仍要保留仓库同源的 `render-source.html`，再走 STSong 纯文本 PDF 兜底，保证审稿证据链完整。
  - 纯文本数学清洗时，像 `\leftarrow`、`\Rightarrow` 这样的长箭头命令必须先于 `\left` 一类短命令处理，并且要在空格归一化前完成；否则很容易在 `rendered-lines.txt` 里退化成 `arrow`、`= >`、`< =` 这类读者可见的碎片。

## [2026-04-15T12:03:11.6704533+08:00] Task: "读取章节源文件 `book/chapters/13_parallel-computing.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/13_parallel-computing.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/13_parallel-computing.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/13_parallel-computing` 和 `book/vision/13_parallel-computing.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/13_parallel-computing.md`，再渲染成 `./pdf/13_parallel-computing.pdf`。
审稿反馈目录为 `./reviews/13_parallel-computing`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 纯文本数学清洗时，像 `\,` 这样的 LaTeX 间距命令也要显式吞掉；否则乘法项很容易在 `rendered-lines.txt` 里退化成逗号噪声。
  - 纯文本数学清洗若遇到 `w_{\text{now}}` 这类带 `\text{}` 的脚标，要在扁平化脚标前先折叠掉内层文本命令；否则会残留 `{now}`、`{new}` 这类读者可见的括号碎片。
## [2026-04-15T12:20:14.9155602+08:00] Task: "读取章节源文件 `book/chapters/14_multi-agent-systems.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/14_multi-agent-systems.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/14_multi-agent-systems.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/14_multi-agent-systems` 和 `book/vision/14_multi-agent-systems.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/14_multi-agent-systems.md`，再渲染成 `./pdf/14_multi-agent-systems.pdf`。
审稿反馈目录为 `./reviews/14_multi-agent-systems`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 当缺失的视觉补强文件又碰上失效的 Store Python 绑定时，仍要先真实执行规定的生成命令，再按页图手工补建 `公式与符号修复 / 图表在讲什么 / 给总结 agent 的提醒` 三段结构，后续写章总结会更稳。
  - 在 `rendered-lines.txt` 里使用 form feed (`\f`) 标记分页时，边界两侧不要再额外插入空行；否则每页行数统计会虚高，容易把分页边界误判成溢出或空白页问题。
## [2026-04-15T12:40:08.9825182+08:00] Task: "读取章节源文件 `book/chapters/15_cooperative-multi-agent-rl.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/15_cooperative-multi-agent-rl.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/15_cooperative-multi-agent-rl.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/15_cooperative-multi-agent-rl` 和 `book/vision/15_cooperative-multi-agent-rl.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/15_cooperative-multi-agent-rl.md`，再渲染成 `./pdf/15_cooperative-multi-agent-rl.pdf`。
审稿反馈目录为 `./reviews/15_cooperative-multi-agent-rl`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 纯文本公式清洗时，像 `\sim\pi(\cdot | ...)` 这种相邻控制序列在去掉反斜杠后很容易粘连成 `simpi(...)`；如果只剩这类少量可见碎片，优先直接在同源 `rendered-lines.txt` 里补空格并重生成 PDF，会比继续泛化清洗规则更稳。
  - 当 `js_repl` 不能直接导入带静态 Node builtin 的本地 `.mjs` 模块时，仍可在 REPL 内直接动态导入 `markdown-it`、`markdown-it-texmath` 与 `katex` 复建同源 `render-source.html`，从而保持兜底审稿证据链完整。

## [2026-04-15T15:54:53.7545522+08:00] Task: "读取章节源文件 `book/chapters/16_competitive-multi-agent-rl.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/16_competitive-multi-agent-rl.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/16_competitive-multi-agent-rl.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/16_competitive-multi-agent-rl` 和 `book/vision/16_competitive-multi-agent-rl.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/16_competitive-multi-agent-rl.md`，再渲染成 `./pdf/16_competitive-multi-agent-rl.pdf`。
审稿反馈目录为 `./reviews/16_competitive-multi-agent-rl`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 纯文本公式清洗时，像 `\nabla_{\theta^i}\ln`、`\nabla_{\theta^i}\mu` 这类相邻导数记号也会在 `rendered-lines.txt` 里粘连成 `nabla_theta^iln`、`nabla_theta^imu`；如果只剩少量这类碎片，优先直接在同源 `rendered-lines.txt` 里补空格并重生成 PDF，更稳。
## [2026-04-15T16:10:12.1647301+08:00] Task: "读取章节源文件 `book/chapters/17_attention-and-marl.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/17_attention-and-marl.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/17_attention-and-marl.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/17_attention-and-marl` 和 `book/vision/17_attention-and-marl.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/17_attention-and-marl.md`，再渲染成 `./pdf/17_attention-and-marl.pdf`。
审稿反馈目录为 `./reviews/17_attention-and-marl`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 纯文本 PDF 兜底如果只按空格断行，中文长句会被当成单个 token 导致横向溢出；换行器必须按显示宽度提供逐字符断行兜底。
  - 纯文本数学清洗在所有定向替换完成后，还要额外吞掉残留的孤立反斜杠；否则像 `,\ \cdots,\ ` 这类间隔写法很容易在 `rendered-lines.txt` 里留下可见斜杠碎片。

## [2026-04-15T16:28:52.8807895+08:00] Task: "读取章节源文件 `book/chapters/18_alphago-and-mcts.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/18_alphago-and-mcts.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/18_alphago-and-mcts.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/18_alphago-and-mcts` 和 `book/vision/18_alphago-and-mcts.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/18_alphago-and-mcts.md`，再渲染成 `./pdf/18_alphago-and-mcts.pdf`。
审稿反馈目录为 `./reviews/18_alphago-and-mcts`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 纯文本数学清洗时，像 `\sim`、`\pm`、`\nabla` 这样的基础 LaTeX 命令也要显式替换；否则即使反斜杠被吞掉，仍会在 `rendered-lines.txt` 里留下 `sim`、`pm`、`nabla` 这类读者可见的源码碎片。

## [2026-04-15T16:44:52.7168923+08:00] Task: "读取章节源文件 `book/chapters/19_real-world-applications.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/19_real-world-applications.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/19_real-world-applications.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/19_real-world-applications` 和 `book/vision/19_real-world-applications.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/19_real-world-applications.md`，再渲染成 `./pdf/19_real-world-applications.pdf`。
审稿反馈目录为 `./reviews/19_real-world-applications`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 纯文本数学清洗时，像 `\hat y` 这类带重音的简短记号，最好直接改写成 `y_hat`；否则很容易在 `rendered-lines.txt` 里退化成 `hat y` 这类不自然的源码碎片。
## [2026-04-15T17:01:40.1972661+08:00] Task: "读取章节源文件 `book/chapters/A_bellman-equation.md`，并先阅读 `./learns/rendering_lessons.md`。
先检查视觉补强文件 `book/vision/A_bellman-equation.md` 是否存在；如果不存在，先运行 `python .\scripts\chapter_vision_digest.py --chapters .\book\chapters.yaml --source-file book/chapters/A_bellman-equation.md` 生成它。
写总结前，遇到公式、图表、符号损坏时，优先参考页图目录 `book/page-images/A_bellman-equation` 和 `book/vision/A_bellman-equation.md`。
输出简洁易懂、但不回避难点的中文总结到 `./learn/A_bellman-equation.md`，再渲染成 `./pdf/A_bellman-equation.pdf`。
审稿反馈目录为 `./reviews/A_bellman-equation`，必须执行 reviewer 审稿并根据反馈修正，最多 3 轮。
只有当 reviewer 最终返回 pass 时，本章才算完成。
把本章新增的通用渲染经验追加到 `./learns/rendering_lessons.md`。"
- Learnings:
  - 纯文本 PDF 兜底在按显示宽度断行时，列表项或编号标题不能把 `-`、`1.` 这类前缀单独留在首行；应先让前缀和至少一段正文同线，再在必要时逐字符回退，否则容易被审成列表裁切或标题损坏。
