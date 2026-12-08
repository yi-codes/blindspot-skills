#!/usr/bin/env node
/**
 * 真实浏览器里的横向溢出检查。
 *
 * 为什么必须用浏览器：slop.py / consistency.py 读的是 CSS 文本，判不了"这个页面在 375px
 * 下会不会撑破"。而"手机上整页挤在左半屏、右侧大片白边"是最高频的失败形态之一。
 *
 * 做法：起一个本地静态服务，用一个 harness 页面把目标页装进 iframe，逐个宽度量
 * `scrollWidth - clientWidth`。iframe 里的 media query 按 iframe 自己的视口算，
 * 所以不用真的改窗口大小。量完把结果写进 DOM，用 `--dump-dom` 读回来。
 *
 * 零依赖：Node 自带 http + Chrome headless。不装 Playwright。
 *
 * 用法：
 *   node scripts/overflow.mjs preview/quiet-dark.html
 *   node scripts/overflow.mjs preview/*.html --quiet
 *   node scripts/overflow.mjs --widths 360,414,768,1280 page.html
 */

import { createReadStream, existsSync, readFileSync, statSync } from "node:fs";
import { createServer } from "node:http";
import { extname, resolve } from "node:path";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";

const root = resolve(fileURLToPath(new URL("..", import.meta.url)));
const chrome = process.env.CHROME_PATH || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";

const argv = process.argv.slice(2);
const quiet = argv.includes("--quiet");
const widthArg = argv.indexOf("--widths");
const widths = widthArg >= 0
  ? argv[widthArg + 1].split(",").map((w) => parseInt(w, 10)).filter((w) => Number.isFinite(w) && w > 0)
  : [375, 768, 1280];
const files = argv.filter((a, i) => !a.startsWith("-") && argv[i - 1] !== "--widths");

if (!files.length) {
  console.error("用法: node scripts/overflow.mjs <html...> [--quiet] [--widths 375,768,1280]");
  process.exit(2);
}
if (!existsSync(chrome)) {
  console.error(`找不到 Chrome：${chrome}\n用 CHROME_PATH 环境变量指定可执行文件路径。`);
  process.exit(2);
}

const mime = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".svg": "image/svg+xml",
  ".woff2": "font/woff2",
  ".woff": "font/woff",
};

const HARNESS = `<!doctype html>
<meta charset="utf-8">
<title>overflow harness</title>
<body>
<pre id="result">PENDING</pre>
<script>
const target = new URLSearchParams(location.search).get("target");
const widths = __WIDTHS__;
const frames = widths.map((w) => {
  const f = document.createElement("iframe");
  f.style.cssText = "width:" + w + "px;height:900px;border:0;display:block";
  f.src = target;
  document.body.appendChild(f);
  return f;
});

function measure(frame, width) {
  const doc = frame.contentDocument;
  if (!doc) return { width, error: "跨域，读不到文档" };
  // iframe 还没加载完时 contentDocument 是 about:blank，量出来的是空文档。
  // 这种情况必须报错，不能当成"没有溢出"放过去。
  const href = frame.contentWindow ? frame.contentWindow.location.href : "";
  if (doc.readyState !== "complete" || href === "about:blank" || !doc.body) {
    return { width, error: "iframe 没加载完（readyState=" + doc.readyState
      + ", href=" + href.slice(0, 40) + "）" };
  }
  const de = doc.documentElement;
  const client = de.clientWidth;
  const overflow = de.scrollWidth - client;
  const offenders = [];
  if (overflow > 1) {
    for (const el of doc.querySelectorAll("body *")) {
      const r = el.getBoundingClientRect();
      if (r.width === 0 && r.height === 0) continue;
      if (r.right > client + 1) {
        offenders.push({
          tag: el.tagName.toLowerCase(),
          cls: (el.getAttribute("class") || "").slice(0, 60),
          right: Math.round(r.right),
        });
        if (offenders.length >= 5) break;
      }
    }
  }
  return {
    width,
    clientWidth: client,
    scrollWidth: de.scrollWidth,
    overflow,
    hasViewportMeta: !!doc.querySelector('meta[name="viewport"]'),
    mediaRuleCount: (() => {
      let n = 0;
      for (const sheet of doc.styleSheets) {
        try {
          for (const rule of sheet.cssRules) {
            if (rule.type === CSSRule.MEDIA_RULE) n += 1;
          }
        } catch (e) { /* 外域样式表读不到，忽略 */ }
      }
      return n;
    })(),
    offenders,
  };
}

function whenReady(frame, timeoutMs) {
  const start = Date.now();
  return new Promise((res) => {
    const tick = () => {
      const doc = frame.contentDocument;
      const href = frame.contentWindow ? frame.contentWindow.location.href : "";
      const ok = doc && doc.readyState === "complete" && href !== "about:blank"
        && doc.body && doc.body.children.length > 0;
      if (ok) return res(true);
      if (Date.now() - start > timeoutMs) return res(false);
      setTimeout(tick, 40);
    };
    tick();
  });
}

Promise.all(frames.map((f) => whenReady(f, 6000))).then(() => {
  const results = frames.map((f, i) => measure(f, widths[i]));
  document.getElementById("result").textContent = "OVERFLOW_JSON:" + JSON.stringify(results);
}).catch((e) => {
  document.getElementById("result").textContent = "OVERFLOW_JSON:" + JSON.stringify([{ error: String(e) }]);
});
</script>
</body>`;

const EXEMPT_RE = /overflow-ok\s*[:：]\s*(.+?)\s*(?:-->|\n|$)/i;
const MIN_REASON = 12;

const server = createServer((request, response) => {
  const url = new URL(request.url || "/", "http://127.0.0.1");
  if (url.pathname === "/__overflow.html") {
    response.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
    response.end(HARNESS.replace("__WIDTHS__", JSON.stringify(widths)));
    return;
  }
  const relative = decodeURIComponent(url.pathname).replace(/^\/+/, "");
  const file = resolve(root, relative);
  if (!file.startsWith(root)) {
    response.writeHead(403).end("Forbidden");
    return;
  }
  if (!existsSync(file) || !statSync(file).isFile()) {
    response.writeHead(404).end("Not found");
    return;
  }
  response.writeHead(200, { "Content-Type": mime[extname(file)] || "application/octet-stream" });
  createReadStream(file).pipe(response);
});

function dumpDom(url) {
  return new Promise((resolvePromise, rejectPromise) => {
    const child = spawn(chrome, [
      "--headless=new",
      "--disable-gpu",
      "--no-sandbox",
      "--hide-scrollbars",
      "--virtual-time-budget=9000",
      "--dump-dom",
      url,
    ], { stdio: ["ignore", "pipe", "pipe"] });
    let out = "";
    let err = "";
    child.stdout.on("data", (chunk) => { out += chunk; });
    child.stderr.on("data", (chunk) => { err += chunk; });
    child.on("error", rejectPromise);
    child.on("close", () => resolvePromise({ out, err }));
  });
}

await new Promise((res) => server.listen(0, "127.0.0.1", res));
const port = server.address().port;

let totalE = 0;
let totalW = 0;

for (const file of files) {
  const absolute = resolve(file);
  if (!existsSync(absolute)) {
    console.log(`跳过（不存在）: ${file}`);
    continue;
  }
  // 豁免必须留痕：桌面应用样张固定宽度是合理的，但要说清为什么。
  const source = readFileSync(absolute, "utf8");
  const exemptMatch = source.match(EXEMPT_RE);
  const exempt = exemptMatch && exemptMatch[1].trim().length >= MIN_REASON
    ? exemptMatch[1].trim() : null;

  const target = "/" + absolute.slice(root.length + 1).split("/").map(encodeURIComponent).join("/");
  const { out } = await dumpDom(`http://127.0.0.1:${port}/__overflow.html?target=${target}`);
  const marker = out.indexOf("OVERFLOW_JSON:");
  if (marker < 0) {
    console.log(`✗ ${file}   读不到测量结果（Chrome 没跑完？）`);
    totalE += 1;
    continue;
  }
  const json = out.slice(marker + "OVERFLOW_JSON:".length).split("</pre>")[0].trim();
  let results;
  try {
    results = JSON.parse(json.replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">"));
  } catch (e) {
    console.log(`✗ ${file}   测量结果解析失败: ${e.message}`);
    totalE += 1;
    continue;
  }

  const findings = [];
  let saidNoViewport = false;
  let saidNoMedia = false;
  for (const r of results) {
    if (r.error) {
      findings.push(["E", `${r.width}px: ${r.error}`]);
      continue;
    }
    if (r.overflow > 1) {
      const who = r.offenders.map((o) => `${o.tag}${o.cls ? "." + o.cls.split(" ")[0] : ""}→${o.right}px`).join(", ");
      findings.push(["E", `${r.width}px 横向溢出 ${r.overflow}px（视口 ${r.clientWidth}px，内容 ${r.scrollWidth}px）`
        + (who ? `；越界元素：${who}` : "")]);
    }
    if (!r.hasViewportMeta && !saidNoViewport) {
      saidNoViewport = true;
      findings.push(["W", "没有 <meta name=\"viewport\">，手机上会按桌面宽度渲染"]);
    }
    if (r.mediaRuleCount === 0 && !saidNoMedia) {
      saidNoMedia = true;
      findings.push(["W", "整套 CSS 里没有任何 @media 规则，等于没做响应式"]);
    }
  }

  const errs = findings.filter((f) => f[0] === "E");
  if (exempt && errs.length) {
    for (const f of findings) {
      if (f[0] === "E") f[0] = "I";
    }
    findings.push(["I", `已豁免：${exempt}`]);
  }
  const realErrs = findings.filter((f) => f[0] === "E");
  totalE += realErrs.length;
  totalW += findings.filter((f) => f[0] === "W").length;
  if (quiet && !realErrs.length) continue;
  console.log(`\n${realErrs.length ? "✗" : "✓"} ${file}   E${realErrs.length} W${findings.filter((f) => f[0] === "W").length}`);
  for (const [level, msg] of findings) {
    const color = { E: "31", W: "33", I: "36" }[level] || "33";
    console.log(`    \x1b[${color}m${level}\x1b[0m ${msg}`);
  }
}

server.close();
console.log(`\n合计: ${totalE} 错误 / ${totalW} 警告（宽度 ${widths.join(", ")}px）`);
process.exit(totalE ? 1 : 0);
