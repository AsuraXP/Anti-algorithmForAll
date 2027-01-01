# Any task

Use this for any task. It needs no knowledge of the field, so it applies where no other playbook exists. Read the domain playbook too when one matches; this method still applies inside it.

## Step 1: name the default

Set the details aside for a moment. If you had to answer this exact request in one sentence, what would you say? Write it down: "the default here is X."

The default is the answer that feels right because everyone gives it. That is why it is the one to check first.

## Step 2: find what is specific

Answer these from the request and its context only. Write "not given" where the answer is unknown.

- Who will use the result, and what do they already know?
- What will they do with it?
- What is already fixed: format, tools, wording, rules, work that exists?
- What does being wrong cost, and who pays?
- What is around this thing that a general answer would ignore?
- What has already been tried, or rejected, and why?

If the answers are "not given", say so in the work or ask one short question. Do not fill the gap with invented facts.

## Step 3: move with a fact

Choose the option that only this case's facts support. Each choice that departs from the default needs one sentence of reason, and that sentence must contain a fact from step 2.

If you cannot write that sentence, keep the default. An unexplained departure is also generic.

## Step 4: stay inside the correct answer

Some tasks have a right answer, a safety limit, a professional or legal standard, or a form someone else fixed. In those, the established answer governs. This method changes only the open choices inside it: wording, order, example, emphasis, the angle of the explanation.

A different answer is never worth a wrong one. If the user asked for the standard or expected version, give it.

A form picked from a seed (a table, a checklist, a story) applies only where the user left the form open. If they asked for a format, keep it.

## Step 5: try the escape once

Compare the move with the common escapes:

- The opposite of the default: "short instead of long", "simple instead of thorough".
- A clever frame borrowed from elsewhere, laid over the task.
- The old template with new names.
- A stock metaphor or a stock structure.
- A twist that sounds deep and has no fact behind it.

If the move is one of these, go back to step 2 and find the fact that should drive it.

## Step 6: check and log

Ask three questions:

1. Could this answer fit a different case without changes? If yes, it is too general.
2. Is this what most people would produce first? If yes, move it.
3. Can the reason for this choice be stated in one sentence, using a fact about this case? If not, the choice has no reason.

Record the main move in the move log, in a few plain words, so the next answer can be compared with it:

`python3 scripts/moves.py add "<area>: <the move in plain words>"`

## When the request is thin

If the request is short and the user wants the work now, roll a seed: `python3 scripts/seed.py any`. Use the result as the starting point and tie it to a fact with one sentence, or roll again. If the work is long or costly, ask one short question first, about who it is for or what cannot change.
