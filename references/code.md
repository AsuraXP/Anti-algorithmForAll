# Code

Applies to: architecture, module layout, naming, APIs, data structures, tests, debugging, refactors, scripts, configs. Does not override the repo's existing conventions, style guide, or the user's stack choice. Those are standing rules.

## The default

The first design that comes to mind is the textbook one: a service layer with a repository, a config file with every option, an event bus, a plugin system, names like `DataManager`, `handler`, `process`, `utils.py`, a retry wrapper with exponential backoff, and a test for every getter. It looks professional. It is the average of thousands of repos, so it fits none of them well.

Say the default to yourself first: "the default here is X." Then ask what this codebase actually does.

## Where the choice should come from

- The code that already exists: its naming, its file sizes, how it handles errors, what it already imports. Match it unless it is the problem.
- The real input: its size, shape, how messy it is, where it comes from, how often it runs.
- The failure that costs most here: lost data, a slow start, a silent wrong answer, a crash at 3 a.m.
- Who reads it next: a beginner, the maintainer, a reviewer who hates magic.
- What cannot change: a public API, a file format, a deployed schema, a dependency the team will not add.

A good design could only belong to this repo. A default design could be pasted into any repo.

## Moves that fit

- Name things from the domain the code serves: `invoice_reconciler`, `pending_refund`, `grid_cell`, not `manager`, `helper`, `processor`, `data`, `item`. A name should tell a reader what the thing is for.
- Pick the simplest structure that the real input needs. One function and a loop may be the right design for a script that runs once.
- Make the expensive or risky step visible: a dry-run flag, a check at startup, a log line that says what was skipped.
- Choose the failure mode on purpose: fail loudly on bad input, or skip and count it, and say which.
- Cut a layer instead of adding one. Delete dead config before adding a system to manage it.
- Use the standard library if the repo has no dependency. Do not add a package for one function.
- Prefer a table or a data file over a chain of `if` branches when the cases are data.

## Traps the escape creates

- An event bus, state machine, or plugin system added to look sophisticated, when a function would do.
- A clever abstraction that only one caller uses.
- Swapping "the obvious framework" for "the anti-framework": a hand-rolled ORM, a custom DSL, a bespoke DI container. That is the opposite cliché.
- Names that are cute but unclear, like `Sentinel`, `Oracle`, `Nexus`, `Forge`.
- Generic tests that check the framework, not the behaviour. Test the case that broke before, the edge in this data, and the failure you named.
- Rewriting working code to be "cleaner" when the task was a bug fix. Fix the bug; mention the rest.

## Correctness first

A different design is never worth a wrong answer. Before showing:

1. Does it run? Run the tests or the script on a real input, not only a mental trace.
2. Does it keep the old behaviour that the user did not ask to change?
3. Does it handle the input that this project actually has, including empty, malformed, and huge cases?
4. Is every new name used, and does each new file have a reason?

## Check before showing

1. Could this design fit another repo without changes? If yes, too general.
2. Is this the structure a tutorial would show? If yes, move it.
3. Can I say in one sentence, from a fact about this code, why it is shaped this way?

Run `python3 scripts/check_generic.py <file>` on new code for generic names, stubs, and leftover TODOs.
