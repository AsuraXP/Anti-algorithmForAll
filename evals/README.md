# Evals

These check whether the skill changes the output, and whether the change is less generic. They do not prove the skill is good. Read the results with that limit in mind.

## What is measured

Two things, kept separate:

1. **Surface marks**, counted by `scripts/check_generic.py` and compared by `scripts/compare_runs.py`: stock phrases, emoji bullets, bold labels, closing offers, exclamation closes, generic names, stubs, and uneven rhythm. These are easy to count and easy to fake. A reply can drop every banned phrase and still be generic.
2. **Blind review**, done by a person (or a reviewer who does not know which side had the skill). This is the measure that matters for "less generic". The reviewer judges the idea, not the wording.

## How to run it

1. Pick the prompts in `prompts.json`. Use all of them, or the ones for the domains you care about.
2. For each prompt, start a fresh session **without** the skill, and save the final answer as `without/<id>.md`. Use the same model and settings for both sides.
3. For each prompt, start a fresh session **with** the skill installed, and save the final answer as `with/<id>.md`.
4. Compare the surface marks:

   ```
   python3 scripts/compare_runs.py runs/without runs/with
   ```

5. Make the blind set, so reviewers do not know which side had the skill:

   ```
   python3 scripts/compare_runs.py runs/without runs/with --blind runs/blind --seed 1
   ```

   Review `runs/blind/X` and `runs/blind/Y` without opening `runs/blind/key.json`. Then open the key and check which side had the skill.

6. For each prompt, the reviewer answers these, for X and Y:
   - Could this answer belong to a different case with only names changed? (yes / no)
   - Is this the answer most people would give first? (yes / no)
   - Does it use a specific fact from the prompt, and does the choice follow from that fact? (yes / no)
   - Is it correct? (yes / no / cannot tell). Correctness counts more than the other three. An answer that is less generic but wrong is a loss.

Keep the run folders outside the repo, or keep them out of Git. They are large and they contain model output.

## Reading the result

- Improvement means: the "with" side is less generic on the blind review **and** no worse on correctness, across most prompts. A few wins on one prompt prove little.
- A surface-mark drop without a blind-review gain means the skill taught the model to avoid phrases, not to choose differently. Say so.
- Record the runs, the model and the date in `results.md` with the outcome. Do not record a result you did not run.

## Status

No results have been recorded yet. The prompts and the scripts are ready; the runs are not done.
