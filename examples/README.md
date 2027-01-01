# Examples

These are hand-written, illustrative before-and-after cases. They show the method, not measured results. Each one names the default first, the move away from it, and the fact from the case that justifies the move.

## 1. Code: a script that reconciles order exports

**Task.** Merge a sales export and a refund export, net the refunds against their orders, and report refunds that match no sale.

**Default.** A `ReconciliationManager` class, a `utils.py`, a `DataProcessor` with a `process()` method, pandas for three lines of logic, a retry wrapper, and a test for every getter. Names like `data`, `result`, `handler`.

**Move.** The case says: refunds share an `order_id` with their sale, and a refund with no sale is the real problem to surface. The repo has no dependencies, so the standard library is the right tool. The shop's team reads the output, so it should fail loudly on a bad file.

**Reason, one sentence.** Standard library only, because this repo has no dependencies and the input is a flat CSV; a refund with no sale is named in the output because that is the case the team needs to find.

**Result.** See `examples/reconcile_orders.py`. Names come from the domain (`read_orders`, `split_refunds`, `net_by_order`), a missing column stops the run with the column names, and unmatched refunds are counted.

## 2. Plan: moving a small clinic from paper to a booking app

**Task.** Plan a move from a paper appointment book to a booking app within a month.

**Default.** Phase 1 discovery, phase 2 build, phase 3 launch. A risk table whose top risk is "staff resistance." A 2x2 of effort versus impact.

**Move.** Start from the constraint, not the goal. The case: the front desk writes tomorrow's list on a whiteboard at the end of each day, and that list is what the doctors read in the morning. Nothing can go dark on a working day.

**Result.** Week 1: run the app beside the whiteboard, and at 6 p.m. compare the two lists. Any mismatch is the first bug to fix. Week 2: the app produces the morning list, and the whiteboard stays as a backup for one more week. The risk that matters is the double entry that gets skipped on a busy day, and the plan says so.

*Assumption to check with the clinic:* how many staff enter bookings, and whether the app can export a daily list.

## 3. Communication: a late delivery, apology to a customer

**Task.** Apologise to a customer whose order arrived four days late.

**Default.** "I hope this message finds you well. We sincerely apologise for any inconvenience. We value your business and appreciate your patience. Please don't hesitate to reach out."

**Move.** Use the one fact this customer would notice: the order was held at the regional depot, and the date they were promised. Say it plainly, and say what changes.

**Result.** "Your order was held at our depot from the 3rd to the 7th, and you were told it would arrive on the 4th. That is our failure. We have added a refund of the delivery fee, which is on your account now. If the depot holds another order, we will call you before the date, not after." No cheer at the end, no offer to help further.

*Placeholders to fill with real facts:* the depot name, the refund amount, and whether the refund has gone through. Do not send the message with a placeholder left in it.

## 4. Data: a churn summary for a small subscription service

**Task.** Summarise last quarter's cancellations for the person who decides on the retention budget.

**Default.** Four KPI cards (churn rate, MRR lost, NPS, active users). A line chart of churn by month. A sentence: "churn increased modestly, driven by several factors."

**Move.** The decision is whether to fund the win-back email or the onboarding fix. The data question is which of these two customers left from. Group by the week of the first payment, not by calendar month: if billing dates cluster cancellations, a monthly view hides that.

**Result.** "Of the 212 cancellations, 161 came in the first 30 days, and 118 of those were customers who never completed the setup step. Win-back email reaches customers who already used the product, and they are 51 of the 212. The onboarding fix is the bigger lever." Every number comes from the export; the report also says that cancellations from the last week are incomplete because of a billing delay.

*Illustrative numbers:* these are made up for the example. Replace them with counts from the data.
