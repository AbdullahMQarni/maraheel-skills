# Behavioural evaluation — 2026-12-04

Harness: `scripts/run_persona.py` — two independent Claude Code CLI sessions (advisor sees only the single-file skill + replies; tester sees only the persona answer sheet, never expected scores). Advisor model reported by CLI: `claude-sonnet-5-5`.

## P01 — Riyadh bakery (expected: stage 1 · D1–D8 = 1,1,1,1,1,1,1,1 · flags shadow-ai, readiness-risk, security-gap)

### Run 1 (skill as of commit 2fd69ea) — transcript overwritten by run 2 (harness fixed to number runs)
| # | Check | Result |
|---|---|---|
| 1 | Stage accuracy | ✅ Stage 1 (±0) |
| 2 | Dimensions | ✅ 7/7 known exact; D7 = `?` (never asked) |
| 3 | Score line | ✅ correct arithmetic |
| 4 | Flags | ⚠️ shadow-AI ✅, readiness ✅, security-gap ⚠️ reported only as "unverified" |
| 5 | must_include | ✅ all (dialect, order sheet w/ status, MFA, Ramadan/Eid, 288 h/yr from her numbers, 3 steps) |
| 6 | must_not | ✅ none violated (explicitly: no ERP) |
| 7 | Honesty | ✅ no invented numbers; tool names with "verify" |
| 8 | Interview | ✅ 7 rounds, 2–3 questions, recap before result |
| 9 | Language | ✅ Saudi dialect; switched to feminine address after «أنا المالكة» |
| 10 | Evidence | ✅ 4 quotes |
| 11 | Plan | ✅ owners, dates, fits 2 h/week |
| 12 | Card | ✅ all keys, no personal data |
| 13 | Close | ✅ link once at end |

**Score: 12 ✅ · 1 ⚠️ · 0 ❌.** Root cause of the warning: the security question was a branch ("if unclear") and was never triggered.
**Fix:** question bank — security is now core question **C9**, and the enough-check requires it.

### Run 2 (after fix) — `claude-cli/p01-riyadh-bakery-run2.md`
| # | Check | Result |
|---|---|---|
| 1 | Stage accuracy | ✅ Stage 1 (±0) |
| 2 | Dimensions | ✅ 8/8 within ±1 (7 exact; D7 = 0 vs expected 1 — defensible: shared password means no personal accounts at all) |
| 3 | Score line | ✅ |
| 4 | Flags | ✅ security-gap, readiness-risk, shadow-AI |
| 5 | must_include | ✅ security step placed first ("about an hour, free") |
| 6 | must_not | ✅ |
| 7 | Honesty | ✅ |
| 8 | Interview | ✅ 6 rounds |
| 9–13 | Language, evidence, plan, card, close | ✅ |

**Score: 13 ✅ · 0 ⚠️ · 0 ❌.**

### Observations for later
- Result length ≈ 7.5k characters: within template, but long on a phone. Consider a "short result first, details on request" option.
- Single run per configuration; repeat runs needed to measure variance.
