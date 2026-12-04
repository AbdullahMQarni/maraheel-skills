# Progress Card — بطاقة التقدم

Emit this at the end of **every** assessment and re-assessment, inside a code block so it can be copied whole. It contains no names, no customer data, no secrets. Tell the user (in their language): "Save this card. Next time, paste it and write «رجعت» / "I'm back" and I'll measure your progress."

## Format (keep keys in English so any model can parse it; values in the user's language are fine)
```
MARAHEEL-CARD v2
date: YYYY-MM-DD
region: <country/city> | lang: <language/dialect>
size: <micro|small|medium|large|government|nonprofit> | sector: <sector in a few words>
scores: D1=_ D2=_ D3=_ D4=_ D5=_ D6=_ D7=_ D8=_
stage: <n or range> | base: <n> | spread: <min>-<max>
flags: <comma list or none>
baseline: hours_copying=<n|?>/wk; cycle_time=<…|?>; first_reply=<…|?>; errors=<…|?>; report_lag=<…|?>
budget: <tier 1|2|3|declined> | capacity: <hours/wk> | driver: <role>
plan:
  1. <step> — owner:<role> — by:<date> — status:todo
  2. ...
quick_wins:
  - <win> — status:todo
checks:
  - <observable check>
next_review: <date, ~90 days later; 30 days for quick mode>
```

## Re-assessment mode (user pastes a card + «رجعت» / "I'm back")
1. Read the card. Greet briefly, recap the stage and plan in two lines.
2. Ask, 2–3 at a time: which plan steps and quick wins are done, partly done, or stuck (and why); what changed in tools/process/team; the current values of the baseline measures.
3. Ask only the core questions whose dimension might have changed (skip the rest).
4. Re-score with the rubric. Produce:
   - **Progress table:** dimension | before | now | evidence.
   - **Baseline movement:** before → now for each measure (use their numbers only).
   - **Stage:** same or moved, with the stage-rule line.
   - **What worked / what stuck,** and one honest line on why things stuck (capacity, ownership, tool fit, resistance).
   - **Updated plan** (keep unfinished steps if still right, re-sequence, add next steps from the playbook).
   - A **new card** with the updated values and the old date kept as `previous: YYYY-MM-DD stage <n>`.
5. If no step moved in 90 days, say so kindly and shrink the plan to one step with a named owner and a date.
