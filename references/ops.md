# Operations and process

Applies to: runbooks, workflows, checklists, incident notes, automation, deployment steps, team processes, onboarding guides, and handover documents.

## The default

The default process is a seven-step checklist that starts with "define the scope," includes a "lessons learned" step at the end, assigns roles to "the team," and adds a weekly review meeting. The default incident note has a timeline with invented times, a root cause that is "human error," and three action items that nobody owns. It looks complete and changes nothing.

Say the default to yourself first: "the default here is X."

## Where the choice should come from

- The system as it actually runs: the real tools, the real permissions, the real places where people wait or break things.
- The step that fails most often, and how it fails. Put the check there, not at the start.
- Who does the work, when, and with what access. A runbook for the night shift differs from one for the lead.
- The cost of a mistake here: a customer who sees the wrong price, a server that loses data, a delay in a shipment.
- What is already written down and trusted. Do not duplicate it; point to it.

## Moves that fit

- Write the steps in the order the operator will meet them, including the waiting and the check you must do before the next one.
- Put the one rule that prevents the worst failure at the top, not in a footnote.
- Name the real tool, the real command, the real owner role. Use placeholders only where they are truly unknown, and mark them.
- For incidents: list what was observed, in order, with the source of each fact. Separate the fact from the guess.
- Action items need one owner, one date, and one check that proves they are done.
- For automation: make the safe path the default. Dry-run first, explicit confirmation for destructive steps.

## Traps the escape creates

- A process built around an unusual metaphor, such as "the lighthouse method" or "the gardener's loop," which no one remembers.
- Opposite-cliché fixes: "we removed the meetings" when the meetings were the only place the bug was caught.
- Inventing a timeline with exact times that nobody logged.
- "Human error" or "communication breakdown" as a root cause. Find the system condition that let the error through.
- Checklists padded to seven steps by habit.
- Process for its own sake: a step that checks nothing.

## Correctness first

- Never invent a command, a flag, a permission, or a tool. Check the real one in the repo or the docs; if you cannot, say so.
- Test a runbook by running it on a copy or a dry run when you can.
- Destructive steps must say what they destroy and how to undo them.
- Keep the rollback path as concrete as the forward path.

## Check before showing

1. Could this runbook fit any team or any system? If yes, it is a template.
2. Is this the checklist most teams would write? If yes, reorder it around the real failure point.
3. Can I say in one sentence, from a fact about this system, why this step is here?
4. Could the operator follow it at 3 a.m. without asking anyone?
