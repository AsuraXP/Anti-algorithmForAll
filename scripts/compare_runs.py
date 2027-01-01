#!/usr/bin/env python3
import argparse
import json
import os
import random
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_generic

SKIP = {".json", ".md_key"}


def outputs(folder):
    if not os.path.isdir(folder):
        sys.exit(f"not a folder: {folder}")
    names = {}
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if os.path.isfile(path) and os.path.splitext(name)[1] not in SKIP and not name.endswith(".svg"):
            names[name] = path
    return names


def score_file(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    mode = "code" if path.endswith(check_generic.CODE_EXTENSIONS) else "text"
    return check_generic.evaluate(text, mode)


def blind(a_dir, b_dir, names, seed, out_dir):
    rng = random.Random(seed)
    key = {}
    os.makedirs(os.path.join(out_dir, "X"), exist_ok=True)
    os.makedirs(os.path.join(out_dir, "Y"), exist_ok=True)
    for name in names:
        pair = [("A", os.path.join(a_dir, name)), ("B", os.path.join(b_dir, name))]
        rng.shuffle(pair)
        key[name] = {"X": pair[0][0], "Y": pair[1][0]}
        shutil.copyfile(pair[0][1], os.path.join(out_dir, "X", name))
        shutil.copyfile(pair[1][1], os.path.join(out_dir, "Y", name))
    with open(os.path.join(out_dir, "key.json"), "w", encoding="utf-8") as f:
        json.dump(key, f, indent=2)
    return key


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(
        description="Compare generic-mark scores for two folders of outputs with the same file names.")
    ap.add_argument("a_dir", help="outputs without the skill")
    ap.add_argument("b_dir", help="outputs with the skill")
    ap.add_argument("--blind", metavar="OUT_DIR", help="write shuffled X/Y copies and a key.json for blind review")
    ap.add_argument("--seed", type=int, default=1, help="shuffle seed for --blind")
    args = ap.parse_args()

    a_files, b_files = outputs(args.a_dir), outputs(args.b_dir)
    shared = sorted(set(a_files) & set(b_files))
    only = sorted(set(a_files) ^ set(b_files))
    if not shared:
        sys.exit("no file names in common between the two folders")
    if only:
        print(f"skipped, present in one folder only: {', '.join(only)}", file=sys.stderr)

    if args.blind:
        blind(args.a_dir, args.b_dir, shared, args.seed, args.blind)
        print(f"blind set written to {args.blind}/X and {args.blind}/Y; the key is in {args.blind}/key.json")
        print("review X and Y without opening key.json, then compare.")
        return

    print(f"{'file':<28}{'without':>10}{'with':>10}{'weak (w/o, with)':>22}")
    wins = ties = losses = 0
    total_a = total_b = 0.0
    for name in shared:
        a = score_file(a_files[name])
        b = score_file(b_files[name])
        total_a += a["marks_per_100_words"]
        total_b += b["marks_per_100_words"]
        if b["marks_per_100_words"] < a["marks_per_100_words"]:
            wins += 1
        elif b["marks_per_100_words"] > a["marks_per_100_words"]:
            losses += 1
        else:
            ties += 1
        weak = f"{sum(len(v) if isinstance(v, list) else 1 for v in a['weak_marks'].values())}, " \
               f"{sum(len(v) if isinstance(v, list) else 1 for v in b['weak_marks'].values())}"
        print(f"{name:<28}{a['marks_per_100_words']:>10}{b['marks_per_100_words']:>10}{weak:>22}")
    n = len(shared)
    print()
    print(f"files: {n}   with skill lower: {wins}   equal: {ties}   with skill higher: {losses}")
    print(f"mean marks per 100 words: without {total_a / n:.2f}, with {total_b / n:.2f}")
    print("note: this counts stock phrases and surface habits only. It cannot tell whether the idea is generic; use the blind review for that.")


if __name__ == "__main__":
    main()
