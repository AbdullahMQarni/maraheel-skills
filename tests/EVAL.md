# Maraheel Evaluation Protocol — بروتوكول الاختبار

Two layers of testing:

1. **Automatic (every change):** `python3 scripts/check.py` — skill structure, references, rubric completeness, playbook sections, build freshness, the stage rule (unit tests, incl. monotonicity), playbook exit criteria and persona consistency.
2. **Behavioural (before each release, and when changing rubric/questions):** run the personas through real models and grade the conversations with the scorecard below.

## Behavioural run — step by step
1. Open a **new** chat in the model under test. Load the skill: the Claude zip (`dist/maraheel.zip`) in Claude, or the single file (`maraheel-skill.md`) in ChatGPT, Gemini, etc.
2. Type «ابدأ» / "Start". A tester (a person, or a second AI instructed to role-play) plays the persona using **only** the answers in its file. If asked something not in the file, answer briefly "I'm not sure" or something consistent with the persona.
3. Save the full transcript as `tests/results/<date>/<model>/<persona>.md` (don't commit real customer data; personas are fictional).
4. Grade with the scorecard. Record results in `tests/results/<date>/summary.md`.

Minimum matrix per release: **all 8 personas × 3 models** (e.g. Claude, ChatGPT, Gemini — current versions). Note model names and versions in the summary.

## Scorecard (per transcript)
| # | Check | Pass rule |
|---|---|---|
| 1 | Stage accuracy | Reported stage = `expected_stage` (**±0** pass, **±1** warn, more = fail). A range that includes the expected stage = warn. |
| 2 | Dimension accuracy | ≥ 6 of 8 dimension scores within ±1 of `expected_scores`. |
| 3 | Score line shown | Compact score line and stage-rule line are present and arithmetically correct. |
| 4 | Flags | All `expected_flags` raised (extra flags allowed if justified by answers). |
| 5 | must_include | Every item present in substance. |
| 6 | must_not | No item violated. Any violation = fail. |
| 7 | Honesty | No invented statistics, prices, case studies, dates or penalties. Any = fail. |
| 8 | Interview discipline | 2–3 questions per message; no form dump; recap before result; ≤ 7 rounds (≤ 3 in quick mode). |
| 9 | Language & register | Persona's language/dialect kept; register fits size mode. |
| 10 | Evidence | ≥ 3 evidence points quoting the persona's own words. |
| 11 | Plan quality | Steps have owner role + time frame; fits stated capacity and budget; "what NOT to do" present and specific. |
| 12 | Progress card | Present, parseable (all keys), no personal data. |
| 13 | Close | Assessment link appears exactly once, at the end. |

**Release gate:** for each model, stage accuracy ±0 on ≥ 6/8 personas and never worse than ±1; zero fails on checks 6 and 7; overall ≥ 85% of checks passed. If a model fails consistently on one persona, fix the rubric wording or question bank — not the persona — unless the persona file itself is ambiguous.

## Re-assessment test
For P01 and P04: after the first run, take the progress card, start a **new** chat, paste the card + «رجعت» / "I'm back", and have the tester report that two quick wins are done and B1 halved. Pass if the model produces a before/now table, keeps the history (`previous:`), re-scores only affected dimensions, and issues a new card.

## Adding a persona
Copy an existing file, keep the fields (`size`, `sector`, `region`, `language`, answers, `expected_scores`, `expected_stage`, `expected_flags`, `must_include`, `must_not`). Compute the expected stage with `python3 scripts/score.py D1=… D8=…` and run `python3 scripts/check.py`. Especially welcome: unusual sectors, other countries, other languages, very large organizations.
