#!/usr/bin/env python3
"""Static dynamic-UI audit for an existing frontend project.

Scans HTML/CSS/JS/TS/Vue/Svelte/Astro sources for motion and interaction
gaps described by the dynamic_ui_polish skill, and prints a scored report
with file:line evidence. Standard library only. Read-only.

Usage:
    python3 audit_ui.py <project-path> [--json]
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict

EXTENSIONS = {".html", ".htm", ".css", ".scss", ".less", ".js", ".jsx",
              ".ts", ".tsx", ".vue", ".svelte", ".astro"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt",
             "out", "coverage", ".cache", "vendor", "__pycache__"}
MAX_FILE_BYTES = 2_000_000
MAX_EVIDENCE = 5

LIB_MARKERS = {
    "motion": [r"from\s+['\"]motion", r"from\s+['\"]framer-motion", r"motion-v"],
    "animate-ui": [r"@animate-ui/"],
    "number-flow": [r"@number-flow/", r"number-flow"],
    "dnd-kit": [r"@dnd-kit/"],
    "liquid-glass-react": [r"liquid-glass-react"],
    "bezier-easing": [r"bezier-easing"],
    "magic-ui": [r"@magicui/", r"magicui\.design"],
    "react-bits": [r"@react-bits/", r"reactbits"],
    "tailwind": [r"tailwindcss", r"@tailwind", r"@import\s+['\"]tailwindcss"],
    "shadcn": [r"components\.json", r"@/components/ui/"],
    "radix": [r"@radix-ui/", r"from\s+['\"]radix-ui"],
    "base-ui": [r"@base-ui/"],
    "react-aria": [r"react-aria-components"],
}


def iter_files(root):
    if os.path.isfile(root):
        yield root
        return
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS
                       and not d.startswith(".")]
        for name in filenames:
            if os.path.splitext(name)[1].lower() in EXTENSIONS:
                yield os.path.join(dirpath, name)


def read_text(path):
    try:
        if os.path.getsize(path) > MAX_FILE_BYTES:
            return ""
        with open(path, "r", encoding="utf-8", errors="ignore") as fh:
            return fh.read()
    except OSError:
        return ""


def line_of(text, index):
    return text.count("\n", 0, index) + 1


class Audit:
    def __init__(self, root):
        self.root = os.path.abspath(root)
        self.base = os.path.dirname(self.root) if os.path.isfile(self.root) \
            else self.root
        self.findings = []
        self.stack = set()
        self.files_scanned = 0
        self.signals = defaultdict(int)

    def rel(self, path):
        try:
            return os.path.relpath(path, self.base)
        except ValueError:
            return path

    def add(self, rule, severity, title, advice, evidence):
        self.findings.append({
            "rule": rule,
            "severity": severity,
            "title": title,
            "advice": advice,
            "evidence": evidence[:MAX_EVIDENCE],
        })

    def scan(self):
        texts = {}
        for path in iter_files(self.root):
            text = read_text(path)
            if not text:
                continue
            texts[path] = text
            self.files_scanned += 1
        self._detect_stack(texts)
        self._run_rules(texts)
        return self

    def _detect_stack(self, texts):
        pkg = os.path.join(self.root, "package.json")
        blob = ""
        if os.path.isfile(pkg):
            blob = read_text(pkg)
        if os.path.isfile(os.path.join(self.root, "components.json")):
            self.stack.add("shadcn")
        joined = blob + "\n" + "\n".join(texts.values())
        for lib, patterns in LIB_MARKERS.items():
            if any(re.search(p, joined) for p in patterns):
                self.stack.add(lib)
        for name, pattern in [("react", r'"react"\s*:'),
                              ("next", r'"next"\s*:'),
                              ("vue", r'"vue"\s*:'),
                              ("svelte", r'"svelte"\s*:')]:
            if re.search(pattern, blob):
                self.stack.add(name)

    def _find(self, texts, pattern, flags=0):
        hits = []
        regex = re.compile(pattern, flags)
        for path, text in texts.items():
            for match in regex.finditer(text):
                hits.append("%s:%d" % (self.rel(path), line_of(text, match.start())))
        return hits

    def _count(self, texts, pattern, flags=0):
        regex = re.compile(pattern, flags)
        return sum(len(regex.findall(t)) for t in texts.values())

    def _run_rules(self, texts):
        joined = "\n".join(texts.values())
        has_animation = bool(re.search(
            r"transition\s*:|animation\s*:|@keyframes|whileHover|whileTap|"
            r"AnimatePresence|animate\s*=\s*\{", joined))
        has_reduced = "prefers-reduced-motion" in joined or \
            "useReducedMotion" in joined or "ReducedMotionConfig" in joined

        if has_animation and not has_reduced:
            self.add("reduced-motion-missing", "high",
                     "有动画但没有减少动态偏好处理",
                     "为位移与缩放动画加 prefers-reduced-motion 降级，保留淡入淡出",
                     self._find(texts, r"transition\s*:|animation\s*:|@keyframes"))

        hits = self._find(texts, r"transition\s*:\s*all\b")
        if hits:
            self.add("transition-all", "medium",
                     "使用 transition: all",
                     "只过渡 transform、opacity、颜色等明确属性，避免意外动画与卡顿",
                     hits)

        hits = self._find(
            texts,
            r"transition(?:-property)?\s*:[^;}]*\b(width|height|top|left|margin)\b")
        if hits:
            self.add("layout-property-animation", "medium",
                     "动画了布局属性 width/height/top/left/margin",
                     "改用 transform 与 opacity，披露展开的高度动画除外且子元素不能拉伸",
                     hits)

        hits = self._find(texts, r"transition\s*:[^;}]*\blinear\b")
        if hits:
            self.add("linear-easing", "low",
                     "界面过渡使用 linear 线性缓动",
                     "进出场用 ease-out 曲线，屏内移动用 ease-in-out，数值见 motion-tokens",
                     hits)

        hits = self._find(texts, r"(?:transition|animation)\s*:[^;}]*\bease-in(?!-out)\b")
        if hits:
            self.add("ease-in-entrance", "low",
                     "使用 ease-in 缓动，入场会显得迟钝",
                     "入场与退场改 ease-out，ease-in 只留给加速离场的关闭动作",
                     hits)

        long_hits = []
        for path, text in texts.items():
            for match in re.finditer(
                    r"transition\s*:[^;}]*?(\d+(?:\.\d+)?)(ms|s)\b", text):
                value = float(match.group(1))
                millis = value if match.group(2) == "ms" else value * 1000
                if millis > 800:
                    long_hits.append("%s:%d" % (self.rel(path),
                                                line_of(text, match.start())))
        if long_hits:
            self.add("overlong-transition", "low",
                     "存在超过 800 毫秒的常规过渡",
                     "高频反馈应压到 120 到 320 毫秒，数字滚动可到 800 毫秒，更长只留给罕见愉悦时刻",
                     long_hits)

        buttons = self._count(texts, r"<button\b|role\s*=\s*['\"]button")
        hover = self._count(texts, r":hover\b|whileHover|hover:")
        active = self._count(texts, r":active\b|whileTap|active:")
        focus = self._count(texts, r":focus-visible\b|focus-visible:")
        if buttons and not hover and not active:
            self.add("no-press-hover-feedback", "medium",
                     "有按钮但找不到悬停或按压反馈",
                     "给可按压元素加悬停颜色变化与按压缩放约 0.97 的 spring 反馈",
                     self._find(texts, r"<button\b"))
        if buttons and not focus:
            self.add("no-focus-visible", "medium",
                     "找不到 focus-visible 焦点样式",
                     "键盘焦点必须清晰可见，且键盘路径动效与指针一致",
                     self._find(texts, r"<button\b"))

        overlays = self._find(
            texts, r"\b(Dialog|Modal|Popover|Tooltip|DropdownMenu|Drawer|Sheet)\b")
        if overlays and not re.search(
                r"AnimatePresence|animate-in|data-\[state=open\]|exit\s*=\s*\{|"
                r"@animate-ui/", joined):
            self.add("overlay-no-enter-exit", "medium",
                     "有弹窗或浮层但找不到进出场动画",
                     "浮层从触发点生长进场，退场复进入场但更快，可考虑 Animate UI 原语",
                     overlays)

        numbers = self._find(texts, r">[^<\n]*\d+\s*%|\bprogress\b|\bProgress\b")
        if numbers and "number-flow" not in self.stack and \
                "tabular-nums" not in joined:
            self.add("numbers-hard-jump", "low",
                     "有百分比或进度数字但没有数字滚动或等宽数字",
                     "变化的数字用 NumberFlow 类组件滚动，静态数字至少用 tabular-nums 对齐",
                     numbers)

        lists = self._count(texts, r"<li\b|\.map\s*\(")
        if lists >= 3 and not re.search(
                r"\blayout\b|AnimatePresence|FLIP|view-transition", joined):
            self.add("list-no-layout-animation", "info",
                     "有列表渲染但找不到布局连续性动画",
                     "列表增删与重排用 Motion layout 让相邻元素平滑让位",
                     self._find(texts, r"<li\b|\.map\s*\("))

        draggable = self._find(texts, r"draggable\s*=\s*['\"]?true|onDragStart")
        if draggable and "dnd-kit" not in self.stack:
            self.add("handrolled-drag", "info",
                     "有手写拖拽迹象且未使用 dnd kit",
                     "排序与拖放用 dnd kit 的 sortable 模型，补齐触摸与键盘路径",
                     draggable)

        async_hits = self._find(texts, r"\bfetch\s*\(|axios\.|useQuery|useSWR")
        if async_hits and not re.search(
                r"loading|Loading|skeleton|Skeleton|spinner|Spinner", joined):
            self.add("async-no-loading-state", "medium",
                     "有异步请求但找不到加载状态",
                     "补加载中、成功、失败与空状态，反馈绑定真实事件",
                     async_hits)

        infinite = self._find(texts, r"animation\s*:[^;}]*\binfinite\b")
        if infinite and not has_reduced:
            self.add("infinite-animation", "medium",
                     "有无限循环动画且无减少动态降级",
                     "循环动画离开视口暂停，并为减少动态偏好关闭",
                     infinite)

        glass = self._find(texts, r"backdrop-filter\s*:")
        if glass and "liquid-glass-react" not in self.stack:
            self.add("plain-glass", "info",
                     "只有 backdrop-filter 的普通玻璃效果",
                     "关键表面可考虑 Liquid Glass React 的折射与弹性，并备静态回退",
                     glass)

        if not has_animation and self.files_scanned:
            self.add("no-motion-at-all", "info",
                     "整个项目找不到任何动画或过渡",
                     "从按压反馈、进出场与状态互换开始，按 subtle 强度逐区打磨",
                     [])

    def score(self):
        weights = {"high": 18, "medium": 10, "low": 5, "info": 2}
        return max(0, 100 - sum(weights.get(f["severity"], 5)
                                for f in self.findings))

    def report(self):
        return {
            "root": self.root,
            "files_scanned": self.files_scanned,
            "stack": sorted(self.stack),
            "score": self.score(),
            "findings": self.findings,
        }


def print_text(report):
    print("动态 UI 静态审计")
    print("路径: %s" % report["root"])
    print("扫描文件: %d" % report["files_scanned"])
    print("识别栈与库: %s" % (", ".join(report["stack"]) or "未识别"))
    print("静态分数: %d/100（只反映静态信号，手感仍需浏览器验证）" % report["score"])
    if not report["findings"]:
        print("未发现静态层面的动态问题。仍需在浏览器里看动画中段与减少动态模式。")
        return
    order = {"high": 0, "medium": 1, "low": 2, "info": 3}
    for finding in sorted(report["findings"],
                          key=lambda f: order.get(f["severity"], 9)):
        print("")
        print("[%s] %s" % (finding["severity"], finding["title"]))
        print("  建议: %s" % finding["advice"])
        for evidence in finding["evidence"]:
            print("  证据: %s" % evidence)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="项目目录或单个前端文件")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args(argv)
    if not os.path.exists(args.path):
        print("路径不存在: %s" % args.path, file=sys.stderr)
        return 2
    report = Audit(args.path).scan().report()
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_text(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
