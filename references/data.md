# Data

Applies to: metrics, analysis, statistics, charts, dashboards, reports, spreadsheets, data cleaning, model evaluation, forecasts, and summaries of numbers.

## The default

The first analysis is the average-of-everything report: a mean, a bar chart of the top categories sorted descending, a line chart over time, a paragraph that says "revenue grew 12% while churn stayed flat," and a dashboard with four KPI cards. The conclusion is a number that is true and means nothing to the person who has to act on it.

Say the default to yourself first: "the default here is X."

## Where the choice should come from

- The decision this analysis must support. Ask: what will someone do differently after reading this? Build toward that, not toward the chart set.
- The unit that matters: a customer, a shipment, a patient visit, a plot, a trip. Group by it, not by the column that happens to be first.
- The part of the data that is wrong or missing. Find it before the pretty part. Where it is wrong often decides the answer.
- The comparison that is fair here: same period last year, same cohort, same route, same weight. Pick the baseline from the domain.
- The cost of being wrong: a false alarm, a missed case, a bad price. This sets how much certainty to show.

## Moves that fit

- Lead with the count and the denominator. "412 of 9,300 orders" says more than "4.4%."
- Show the distribution before the mean when the data is skewed. Median plus the worst decile often tells the story.
- Pick the one comparison that answers the question and drop the rest.
- Show the part that does not fit: the cluster, the odd month, the duplicate rows. Explain it or say it is unexplained.
- Put the uncertainty where it changes the decision. A range on the number that matters, not a confidence interval on every bar.
- Name the dataset, its date range, and its known holes in one line. Readers need them to trust anything else.

## Traps the escape creates

- An outlier hunt that ends in "needs further investigation" with no hypothesis tested.
- A dashboard of counts with no decision attached.
- A chart chosen because it looks analytical (a radar chart, a sankey, a heatmap) when a table would read faster.
- Dramatic framing: "shocking," "hidden insight," "the real reason" over a correlation.
- A clever metric invented to look novel, with no agreed definition.
- Rounding or truncating so the chart looks cleaner than the data.
- Exact-looking percentages from a tiny sample.

## Correctness first

- Never change the data to fit the story. If you dropped rows, say how many and why.
- Keep the raw numbers next to the derived ones so the user can check.
- Say what would change the conclusion. If nothing would, the claim is too strong.
- Correlation is not cause. Say so only if the reader might act as if it were.

## Check before showing

1. Could this analysis fit any dataset? If yes, it does not yet use this data's specifics.
2. Is this the first chart and summary anyone would make? If yes, start from the decision instead.
3. Can I say in one sentence, from a fact in this data, why this comparison and this unit were chosen?
4. Are the numbers reproducible from the stated data and steps?
