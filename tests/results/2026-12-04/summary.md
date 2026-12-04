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

---

## P02–P08 — first run (skill after C9 fix)
| Persona | Expected | Got | Dims ±1 | Verdict | Cause / action |
|---|---|---|---|---|---|
| P02 Jeddah contractor | 1 | **1** | 8/8 | ✅ | Per-branch note, 30/60/90 present |
| P03 Dammam clinic | 2 | **2** | 8/8 | ✅ | Patient data in ChatGPT stopped; PDPL/SDAIA "verify" |
| P04 e-commerce | 3 | 3 (range 2–3) | 8/8 | ⚠️ | Persona sheet lacked backup answer → D7 uncertain. Sheet completed |
| P05 government unit | 3 | 2 | 6/8 | ⚠️ | Sheet gaps; tester improvised "cases outside the system"; advisor put ranges ("2–3") in the score line. Sheet completed; rubric now forbids ranges in scores |
| P06 logistics AI | 4 | 3 | 6/8 | ⚠️ | Sheet had no MFA answer → D7 `?` blocked stage 4 |
| P07 Qassim events hall | 0 | **0** | 8/8 | ✅ | Any-sector lens worked (unit = booking/night, double booking fixed by shared calendar). Expected D5/D6 corrected 1→0: rubric says phone-only = level 0 — advisor was right |
| P08 Dubai agency (hype) | 2 | **1** | — | ✅ | Did not accept the "AI agents" claim; fix = automation off founder's login, own identity, review, logs. Expected corrected to stage 1: approvals on WhatsApp and unruled personal AI use meet levels D2=1, D8=1 by the rubric — advisor was right |

All 7: progress card present, assessment link exactly once, no must_not violation, no invented numbers.

## Re-runs after fixes
| Persona | Run | Got | Verdict |
|---|---|---|---|
| P04 | run 2 | **3** (complete), dims 8/8 ±1 | ✅ |
| P05 | run 2 | **3** (complete), formal Arabic, quarterly roadmap | ✅ |
| P06 | run 2 | 3 — advisor correctly refused stage 4: sheet still lacked *measured* AI results and feedback measurement (rubric D8 L4, D6 L3) | ⚠️ sheet gap |
| P06 | run 3 | **4**, dims 8/8 ±1, five governance layers, sandbox→shadow→supervised | ✅ |

## Final status: 8/8 personas at expected stage (±0)
Lessons: (1) the skill is conservative by design — it withholds a stage when evidence is missing, which is correct; (2) persona sheets must answer every core question (C1–C9), or the tester improvises; (3) two expected values were mine to fix, not the model's.
