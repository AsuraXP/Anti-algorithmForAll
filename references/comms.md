# Communication

Applies to: emails, chat messages, announcements, apologies, updates, cover letters, proposals as written text, documentation prose, and copy for people to read. Not for texts whose form a standing rule fixes (a commit message, a README, a license): follow that rule.

## The default

The default message opens with "I hope this email finds you well," states the purpose in a second paragraph, thanks the reader for their time, lists three bullet points of benefits, and ends with "Please don't hesitate to reach out" and a sign-off about looking forward to the opportunity. Every recipient has read it. Nobody acts on it.

Say the default to yourself first: "the default here is X."

## Where the choice should come from

- The reader's situation: what they are doing now, what they already know, what they fear or want, and what they will do with the message.
- The relationship: first contact, a colleague you email daily, a customer who is angry, a board member.
- The one action you need from them, and the date it is needed by.
- The concrete fact that makes this message specific: the order number, the meeting they missed, the thing that broke last Tuesday.
- The register the sender actually uses. Match the team's normal voice, not a formal template.

## Moves that fit

- Put the ask in the first two lines, then the reason. Most readers decide from the opening.
- Use the real detail a person would notice: the exact error, the name of the room, the day of the delay.
- Cut every sentence that could go in any email. If it survives, keep it; if not, delete it.
- Write the short version first, then check whether each sentence earns its place.
- Apologise once, specifically, and then fix the thing.
- End when the message has done its job. No summary line, no cheer.
- Use plain words for bad news. "We shipped the wrong size" beats "we experienced a fulfilment discrepancy."

## Traps the escape creates

- Blunt for the sake of being blunt, where the relationship needs warmth.
- Jokes or a playful tone in a message about money, a death, a breach, or a complaint.
- Invented personal details to sound warm ("I hope the sunshine is treating you well").
- Weird structure used as a badge: a message that is a poem, a telegram, or a list of questions with no context.
- Exact times or figures pasted in to look concrete, when they are not real.
- Opposite-cliché openings: "Not another update," "Let's skip the fluff."

## Correctness first

- Never invent a fact, a deadline, a price, or a commitment. Use real details or ask for them.
- Keep names, figures, dates, and links exactly as given.
- Check the ask: it must be answerable with one reply.
- Tone must fit the stakes. A grim message should not be cute; a light one should not be cold.

## Check before showing

1. Could this message be sent to a different person in a different situation? If yes, it is generic.
2. Is this the email most people would write first? If yes, rewrite the opening.
3. Can I say in one sentence, from a fact about this reader or this situation, why this tone and this order?
4. Does the reader know exactly what to do next?

Run `python3 scripts/check_generic.py <file>` on the draft for the common AI phrases.
