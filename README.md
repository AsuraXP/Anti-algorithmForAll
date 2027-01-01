# Anti-algorithmForAll

An agent skill that stops the safe, average answer an AI reaches for first, in any kind of task.

The method does not depend on knowing the field. The playbooks cover common areas; `references/general.md` covers everything else.

The original [antialgorithm](https://github.com/mankidev/antialgorithm) does this for creative work: names, stories, posters, interfaces, slogans. Its core idea is that the first answer that comes to mind is the average of everything already made. This repo keeps that mechanism and applies it to any task. It ships playbooks for code, data, research, plans, communication, product and ideas, teaching, operations and visual work, plus a general method for everything else.

## What the skill makes an agent do

1. Name the default in one line: "the default here is X."
2. Move away from it using facts from the case: the codebase, the data, the reader, the constraint, the place.
3. Never swap to the well-known opposite. "Serverless instead of a server" is still the average answer.
4. Give each non-default choice a one-sentence reason that comes from this project.
5. If the request is thin, start from a seed rather than from taste, and ask one short question that would make the work fit better.
6. Log the main move of each off-default answer, so that the escape does not turn into the next default.
7. Check before showing: could it belong to another project, is it what most people would make first, and can its reason be stated from a fact about this case?

Correctness, safety, the user's explicit instructions, and standing rules (such as a repo's conventions or a fixed format) always win. A different answer is never worth a wrong one.

## Install

With the skills CLI, following the same pattern as the original:

```
npx skills add AsuraXP/Anti-algorithmForAll
```

As a Claude Code plugin:

```
/plugin marketplace add AsuraXP/Anti-algorithmForAll
/plugin install antialgorithm-for-all@antialgorithm-for-all
```

## Layout

| Path | What it is |
| --- | --- |
| `SKILL.md` | The skill itself. Loaded on any task that has an open choice. |
| `references/general.md` | The method for any task, with no knowledge of the field required. Used everywhere; it is the fallback for tasks that no playbook names. |
| `references/` | Playbooks for common areas: `code`, `data`, `research`, `plan`, `comms`, `product`, `learn`, `ops`, and `visuals` for visual work. |
| `scripts/seed.py` | Rolls a starting point from outside the model's own taste. Kinds: `visual`, `text`, `idea`, `code`, `business`, `learning`, `content`, `data`, and `any`, which is task-neutral and works for any kind of work. |
| `scripts/moves.py` | Lists and records the main moves of recent answers, so escapes do not repeat. |
| `scripts/history.py` | Shared JSONL history used by the two scripts above. Capped at 300 entries, with file locking. |
| `scripts/check_generic.py` | Counts common AI marks in a text or code file: stock phrases, emoji bullets, closing offers, generic names, stubs. Reports three-item lists and the "not X, it's Y" frame as weak signals only. |
| `scripts/compare_runs.py` | Compares outputs with and without the skill, by surface marks, or writes a blind set for human review. |
| `evals/` | Ten prompts across domains, and the protocol for running them with and without the skill. |
| `scripts/rough.py` | Visual only. Makes SVG geometry look drawn by hand. |
| `scripts/check.py` | Visual only. Renders an SVG and checks text, contrast and layout. |
| `examples/` | Illustrative before-and-after cases for several domains. |

## Using the scripts

Run from the skill folder. On Windows, use `python` or `py` if `python3` is not found.

```
python3 scripts/seed.py any
python3 scripts/seed.py code
python3 scripts/seed.py data --no-log
python3 scripts/seed.py visual --only color --keep "method=woodcut"
python3 scripts/moves.py
python3 scripts/moves.py add "plan: run the new app beside the whiteboard for one week"
python3 scripts/check_generic.py answer.md
python3 scripts/compare_runs.py runs/without runs/with
python3 scripts/rough.py poster.svg poster_rough.svg
python3 scripts/check.py poster.svg
```

`--keep "axis=value"` holds an axis fixed while the rest is rolled. `--only <axis>` rolls one axis again. `--no-log` rolls without saving to the history.

Seeds are starting points, not instructions. A seed gives a method, a constraint, a scale, a pressure, a setting and, for creative kinds, a region and an anchor. The skill asks the agent to tie each one to a real fact about the case, and to roll again if it does not fit.

### Requirements

- Python 3.
- `seed.py`, `moves.py`, `history.py`, `check_generic.py` and `rough.py` use only the standard library.
- `check.py` needs numpy, Pillow, and either `rsvg-convert` or the `cairosvg` package with a working cairo library.

### Where history is kept

The history is stored at `~/.local/state/antialgorithm-for-all/history.jsonl`, or at `$XDG_STATE_HOME/antialgorithm-for-all/history.jsonl` if that variable is set. Set `ANTIALGORITHM_FORALL_HISTORY` to a file or folder to change it. The older `ANTIALGORITHM_HISTORY` variable and the original `antialgorithm` history file are read as fallbacks, so an earlier install keeps its seeds and moves.

## Testing

The scripts are checked on known inputs. Whether the skill makes output less generic is a separate question, and it needs the runs described in `evals/README.md`. No such runs have been recorded yet.

Checked in this repo. Every check below was run in the sandbox; none of them measures whether the output is less generic.

- `seed.py` runs for every kind, including the task-neutral `any`, with `--only`, `--keep`, and error handling for unknown axes and bad values. Repeated values are avoided across recent seeds.
- `moves.py` adds and lists moves; bad input exits with a message.
- `check_generic.py` flags stock phrases and generic names in a text and in a code file, and redirects SVG files to `check.py`.
- `rough.py` produces a roughened SVG from a test poster.
- The code in `examples/reconcile_orders.py` runs on a sample file and fails with a clear message on a bad one.

Not yet checked: whether the skill changes output (see `evals/`), and `check.py`'s render path. The sandbox used for development had numpy and Pillow but not a cairo library or `rsvg-convert`, so the rendering step failed with a clear message. Run `python3 scripts/check.py some.svg` on a machine with one of those tools before relying on it.

## Credits and license

The skill's core mechanism, the visual scripts `rough.py` and `check.py`, and the visual rules in `references/visuals.md` come from [mankidev/antialgorithm](https://github.com/mankidev/antialgorithm), used under its MIT license; see `LICENSE`. The domain playbooks, the generalized seed engine, the history migration and the generic-output checker are new in this repo.
