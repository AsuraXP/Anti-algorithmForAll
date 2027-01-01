#!/usr/bin/env python3
import argparse
import json
import re
import sys

BANNED_PHRASES = [
    "in conclusion", "in summary", "overall,", "furthermore", "moreover", "additionally,",
    "delve", "dive into", "unlock the", "leverage", "elevate your", "supercharge",
    "game-changer", "game changer", "cutting-edge", "state-of-the-art", "revolutionize",
    "in today's fast-paced", "in today's digital", "in the ever-evolving", "in today's world",
    "it's important to note", "it is important to note", "it's worth noting", "please note that",
    "as an ai", "as a language model", "i hope this helps", "i hope this email finds you well",
    "let me know if you", "feel free to", "don't hesitate to",
    "happy to help", "in this article", "this guide will", "whether you're a beginner or",
    "from beginners to experts", "in this post", "without further ado", "let's dive",
    "let's explore", "embark on", "tapestry", "the realm of", "a testament to",
    "plays a crucial role", "plays a pivotal role", "navigate the complexities",
    "nestled", "boasts", "offers a wide range", "wide range of", "seamlessly", "seamless",
    "robust solution", "comprehensive guide", "ultimate guide", "everything you need to know",
    "look no further", "we sincerely apologize", "we sincerely apologise", "we value your business",
    "we appreciate your patience", "look forward to", "at the end of the day",
    "streamline", "empower", "harness the power", "transformative", "innovative solution",
]

WORD_PHRASES = ["journey", "landscape", "realm", "multifaceted", "pivotal", "vibrant", "bustling",
                "underscore", "foster", "robust", "unlock", "crucial"]

GENERIC_NAMES = {
    "data", "info", "thing", "stuff", "item", "value", "result", "output", "input",
    "temp", "tmp", "foo", "bar", "baz", "test", "demo", "example", "sample",
    "manager", "handler", "util", "utils", "helper", "process", "handle",
    "data1", "data2", "value1", "value2", "x", "y", "z", "a", "b", "c",
}

CODE_EXTENSIONS = (".py", ".js", ".ts", ".go", ".rs", ".java", ".rb", ".php", ".c", ".cpp", ".sh")

FENCE = re.compile(r"(?s)```.*?```")
QUOTED = re.compile(r"\"[^\"\n]{1,200}\"|`[^`\n]+`|\u201c[^\u201d\n]{1,200}\u201d")
BULLET = re.compile(r"^\s*(?:[-*\u2022]|\d+[.)])\s+(.*)$")
EMOJI = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
BOLD_LABEL = re.compile(r"^\s*\*\*[^*]{2,40}\*\*\s*[:\-]")
QUESTION_HOOK = re.compile(r"(?i)^\s*(have you ever|are you ready|want to know|curious|imagine)\b")
OFFER = re.compile(r"(?i)(let me know if|feel free to|happy to (help|adjust|tailor|redo)|"
                   r"hope this helps|would you like me to|if you'd like, i can|i can also)")
CONTRAST = re.compile(r"(?i)\bit'?s not (just |only )?[^.;:]{2,60}[.;:\u2014-]+\s*it'?s\b")


def prose(text):
    text = FENCE.sub(" ", text)
    return QUOTED.sub(" ", text)


def word_count(text):
    return len(re.findall(r"\w+", text))


def bullet_groups(lines):
    groups, current = [], []
    for line in lines:
        if BULLET.match(line):
            current.append(line)
        else:
            if current:
                groups.append(current)
            current = []
    if current:
        groups.append(current)
    return groups


WEAK = {"three_item_lists", "not_x_its_y_frame"}


def score_text(text):
    marks = {}
    body = prose(text)
    lower = body.lower()

    phrase_hits = [p for p in BANNED_PHRASES if p in lower]
    phrase_hits += [w for w in WORD_PHRASES if re.search(rf"\b{re.escape(w)}\b", lower)]
    if phrase_hits:
        marks["stock_phrases"] = phrase_hits

    lines = [l for l in body.splitlines() if l.strip()]
    groups = bullet_groups(lines)
    three = [g for g in groups if len(g) == 3]
    if three:
        marks["three_item_lists"] = len(three)

    emoji_lines = [l for l in lines if BULLET.match(l) and EMOJI.search(l)]
    if emoji_lines:
        marks["emoji_bullets"] = len(emoji_lines)

    labels = [l for l in lines if BOLD_LABEL.match(l)]
    if labels:
        marks["bold_labels"] = len(labels)

    if any(QUESTION_HOOK.match(l) for l in lines):
        marks["hype_question"] = True

    if lines and lines[-1].rstrip().endswith("!"):
        marks["exclamation_close"] = True

    if OFFER.search(body):
        marks["closing_offer"] = True

    contrasts = CONTRAST.findall(body)
    if contrasts:
        marks["not_x_its_y_frame"] = len(CONTRAST.findall(body))

    if len(lines) >= 6:
        lens = [len(l) for l in lines]
        avg = sum(lens) / len(lens)
        if avg > 0 and all(abs(l - avg) / avg < 0.25 for l in lens):
            marks["even_rhythm"] = True

    return marks


def score_code(text):
    marks = {}
    names = [m.group(1) for m in re.finditer(
        r"(?m)^\s*(?:def|class|const|let|var|function)\s+([A-Za-z_][A-Za-z0-9_]*)", text)]
    generic = sorted({n for n in names if n.lower() in GENERIC_NAMES})
    if generic:
        marks["generic_names"] = generic
    if re.search(r"(?m)^\s*#\s*(TODO|FIXME|XXX)\s*$", text):
        marks["empty_todo"] = True
    if re.search(r"(?m)^\s*pass\s*$", text):
        marks["bare_pass"] = True
    if re.search(r"(?m)^\s*(raise NotImplementedError|// TODO: implement)\b", text):
        marks["unimplemented_stub"] = True
    return marks


def evaluate(text, mode):
    marks = score_code(text) if mode == "code" else score_text(text)
    if mode != "code":
        marks.update(score_code(text) if False else {})
    strong = {k: v for k, v in marks.items() if k not in WEAK}
    weak = {k: v for k, v in marks.items() if k in WEAK}
    count = sum(len(v) if isinstance(v, list) else 1 for v in strong.values())
    words = max(word_count(text), 1)
    return {"marks": strong, "weak_marks": weak, "mark_count": count, "words": words,
            "marks_per_100_words": round(100 * count / words, 2)}


def describe(name, value):
    if isinstance(value, list):
        if name == "stock_phrases":
            return "stock phrase: " + ", ".join(repr(v) for v in value)
        if name == "generic_names":
            return "generic name: " + ", ".join(repr(v) for v in value) + " - name it from the domain"
        return f"{name}: {', '.join(map(str, value))}"
    if value is True:
        return name
    return f"{name}: {value}"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(
        description="Count common generic AI marks in a text or code file. SVG files: use check.py instead.")
    ap.add_argument("file")
    ap.add_argument("--mode", choices=["auto", "text", "code"], default="auto")
    ap.add_argument("--json", action="store_true", help="print the score as JSON")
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
        mode = "code" if args.file.endswith(CODE_EXTENSIONS) else "text"
    result = evaluate(text, mode)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif not result["mark_count"]:
        print(f"no generic marks found ({result['words']} words)")
    else:
        print(f"{result['mark_count']} generic mark(s), {result['marks_per_100_words']} per 100 words, in {args.file}:")
        for name, value in result["marks"].items():
            print(f"- {describe(name, value)}")
    if not args.json and result["weak_marks"]:
        for name, value in result["weak_marks"].items():
            print(f"- weak signal: {describe(name, value)}")
    sys.exit(1 if result["mark_count"] else 0)


if __name__ == "__main__":
    main()
