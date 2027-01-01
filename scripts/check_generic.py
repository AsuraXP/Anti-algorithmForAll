#!/usr/bin/env python3
import argparse
import re
import sys

BANNED_PHRASES = [
    "in conclusion", "in summary", "overall,", "furthermore", "moreover", "additionally,",
    "delve", "dive into", "unlock the", "leverage", "elevate your", "supercharge",
    "game-changer", "game changer", "cutting-edge", "state-of-the-art", "revolutionize",
    "in today's fast-paced", "in today's digital", "in the ever-evolving",
    "it's important to note", "it is important to note", "please note that",
    "as an ai", "as a language model", "i hope this helps", "let me know if you",
    "feel free to", "don't hesitate to", "happy to help", "in this article",
    "this guide will", "whether you're a beginner or", "from beginners to experts",
    "in this post", "without further ado", "let's dive", "let's explore",
    "embark on", "journey", "tapestry", "landscape", "realm", "world of",
    "nestled", "boasts", "offers a wide range", "wide range of",
    "seamless", "robust solution", "comprehensive guide", "ultimate guide",
    "everything you need to know", "look no further",
]

GENERIC_NAMES = {
    "data", "info", "thing", "stuff", "item", "value", "result", "output", "input",
    "temp", "tmp", "foo", "bar", "baz", "test", "demo", "example", "sample",
    "manager", "handler", "util", "utils", "helper", "process", "handle",
    "data1", "data2", "value1", "value2", "x", "y", "z", "a", "b", "c",
}

THREE_LIST = re.compile(r"(?m)^\s*[-*•]\s+.+\n\s*[-*•]\s+.+\n\s*[-*•]\s+.+\s*$")
EMOJI_BULLET = re.compile(r"(?m)^\s*[-*•]\s*[\U0001F300-\U0001FAFF☀-➿]")
BOLD_LABEL = re.compile(r"(?m)^\s*\*\*[^*]{2,40}\*\*\s*[:\-]")
QUESTION_HOOK = re.compile(r"(?im)^\s*(have you ever|are you ready|want to know|curious|imagine)\b")


def check_text(text, path):
    issues = []
    lower = text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lower:
            issues.append(f"banned/generic phrase: {phrase!r}")
    if THREE_LIST.search(text):
        issues.append("three-item list by habit - check if the count is real or just habit")
    if EMOJI_BULLET.search(text):
        issues.append("emoji bullet list - plain sentences would do unless the format asks for it")
    if BOLD_LABEL.search(text):
        issues.append("bold label the user did not ask for")
    if QUESTION_HOOK.search(text):
        issues.append("hype question to the reader")
    lines = [l for l in text.splitlines() if l.strip()]
    if len(lines) >= 6:
        lens = [len(l) for l in lines]
        avg = sum(lens) / len(lens)
        if avg > 0 and all(abs(l - avg) / avg < 0.25 for l in lens):
            issues.append("long even sentences with the same rhythm - vary the shape")
    if re.search(r"(?i)(let me know if you|feel free to|happy to help|i hope this helps)", text):
        issues.append("offer at the end to change/tailor/redo - remove it")
    return issues


def check_code(text, path):
    issues = []
    for m in re.finditer(r"(?m)^\s*(?:def|class|const|let|var|function)\s+([A-Za-z_][A-Za-z0-9_]*)", text):
        name = m.group(1)
        if name.lower() in GENERIC_NAMES:
            issues.append(f"generic name: {name!r} - name it from the domain")
    if re.search(r"(?m)^\s*#\s*(TODO|FIXME|XXX)\s*$", text):
        issues.append("empty TODO/FIXME with no reason")
    if re.search(r"(?m)^\s*pass\s*$", text):
        issues.append("bare pass - is this a stub left as the answer?")
    if re.search(r"(?m)^\s*(raise NotImplementedError|// TODO: implement)\b", text):
        issues.append("unimplemented stub left in the answer")
    return issues


def main():
    ap = argparse.ArgumentParser(description="Check a text/code output for generic AI marks. SVG files: use check.py instead.")
    ap.add_argument("file")
    ap.add_argument("--mode", choices=["auto", "text", "code"], default="auto")
    args = ap.parse_args()
    if args.file.endswith(".svg"):
        sys.exit("SVG file - use scripts/check.py for SVG, not check_generic.py")
    try:
        with open(args.file, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError as e:
        sys.exit(f"could not read {args.file}: {e}")
    mode = args.mode
    if mode == "auto":
        mode = "code" if args.file.endswith((".py", ".js", ".ts", ".go", ".rs", ".java", ".rb", ".php", ".c", ".cpp", ".sh")) else "text"
    issues = check_code(text, args.file) if mode == "code" else check_text(text, args.file)
    if not issues:
        print("no generic marks found")
        return
    print(f"{len(issues)} generic mark(s) in {args.file}:")
    for i in issues:
        print(f"- {i}")
    sys.exit(1)


if __name__ == "__main__":
    main()
