# Prioritization, business case and roadmap

## 1. Cost of standing still (تكلفة البقاء على الوضع الحالي)
Use **only the user's numbers**. Show the formula, label the result "estimate from your numbers", round generously, and skip any part they didn't give.

```
Time cost per year   = hours lost per week (B1) × cost per hour (B6) × working weeks (≈ 48)
Error cost per year  = errors per month (B4) × typical cost of one error (ask) × 12
Slow-cash cost       = mention qualitatively unless they give amounts and days (B2/B5)
Missed revenue       = only if they state it (e.g. "we lose about N orders a week because we reply late")
```
If they give no hourly cost, express time only: "about N hours a year — roughly N/40 work-weeks of someone's time."
Never fill in a number yourself, never cite "industry averages".

## 2. Scoring candidate steps (impact × effort)
For each candidate step (from the playbook, the flags and the pain points), score 1–3:
- **Impact**: moves a lagging core dimension or a flagged risk; relieves a stated pain; moves a baseline measure.
- **Effort**: hours, money, skills, disruption (1 = low effort).
- **Risk** (for AI/data steps): sensitivity of data and reversibility (1 = low risk).
- **Readiness**: prerequisites met? (yes/no — "no" pushes it later).

Priority = Impact − Effort (− Risk for AI steps). Ties go to the step that unlocks others (dependencies first).

| Quadrant | Rule |
|---|---|
| High impact, low effort | Do now → 30-day quick wins |
| High impact, high effort | Plan → main steps with owner and date |
| Low impact, low effort | Do if capacity allows |
| Low impact, high effort | Don't do yet → "What NOT to do" |

## 3. Sequencing rules
1. Security basics (if D7 ≤ 1) and readiness (D1/D3 ≤ 1) come first — they're cheap and protect everything else.
2. Fix the **lowest core dimension** before strengthening the highest (backbone rule: D2 and D4 first).
3. One process at a time; second only when the first runs without the owner pushing.
4. Capacity check: total hours/week of all active steps ≤ the capacity the user stated. If over, cut steps, don't compress dates.
5. Budget tiers in order: tier 1 (free/existing) → tier 2 (small subscriptions) → tier 3 (larger/custom) only after the process is mapped and tier 1–2 proved the need.

## 4. Roadmap formats
**micro/small — 30 + 90 days**
| When | Step | Owner | Done when |
|---|---|---|---|
| Weeks 1–4 | quick wins | role | observable check |
| Months 2–3 | main steps 1–2 | role | check |

**medium — 30/60/90**: same table with three horizons and a weekly 15-minute review.

**large/government — quarters (12–18 months)** with phase gates: each quarter has outcomes, initiatives, owners, budget source, KPI baseline → target, and a gate decision (continue / adjust / stop).

## 5. Value tracking (medium and larger)
For each initiative: baseline → target → actual, reviewed monthly; stop initiatives that miss their gate twice without a clear reason.
