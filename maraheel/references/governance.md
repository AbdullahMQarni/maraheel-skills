# Governance, security and AI risk

Always include a short version in the result; the full version when D8 ≥ 2, shadow AI is flagged, sensitive data is involved, or stage ≥ 3. Name the **type** of local rule and the authority (see `regions.md`), and say "verify the current rule". This is general guidance, not legal advice.

## 1. Security basics (every organization, any stage)
- Personal accounts for everyone; no shared passwords; a password manager.
- Multi-factor authentication on email, banking, accounting and admin accounts.
- Automatic backups, and a **tested** restore at least once a quarter.
- Access by role; remove access the day someone leaves.
- Updates on phones and computers; business devices locked with a PIN.
- Know what to do when something goes wrong: who to call, what to change first.

## 2. Data handling
Simple classification (start here, refine later):
| Class | Examples | AI rule of thumb |
|---|---|---|
| Public | Website text, published prices | Any tool |
| Internal | Procedures, internal reports without personal data | Approved business AI tools |
| Confidential | Customer lists, contracts, financials, pricing | Approved tools with business data terms only; minimum necessary |
| Restricted | Health, ID numbers, bank details, children's data, employee records | Not in AI tools unless legally reviewed, contractually covered and technically controlled |

Check the local data-protection law on: legal basis/consent, sensitive data, transfers outside the country (cloud and AI tools hosted abroad), retention, breach notification. Verify with the regulator.

## 3. AI acceptable-use one-pager (template — adapt and offer to draft)
```
AI USE RULES — <organization> — v1 <date>
1. Approved tools: <list>. Other AI tools need approval from <role>.
2. Never put into any AI tool: passwords, bank/card details, ID numbers, health records,
   named customer or employee data — unless <role> approves a specific, reviewed use.
3. You are responsible for anything you send or publish that AI helped write. Check facts,
   numbers, names and tone before using it.
4. AI does not make final decisions on: hiring, pricing commitments, credit, legal or medical
   matters, or anything irreversible.
5. Tell customers when they are dealing with an AI system where required or where they would expect to know.
6. Report mistakes or worrying outputs to <role>. No blame for reporting.
7. Using AI is encouraged for: <list of approved uses>.
Owner: <role> · Review: every 6 months
```

## 4. AI use-case governance (stage 3–4)
For each AI use case: owner · purpose · data used and its class · tool and contract/data terms · human review step · failure modes and impact · how quality is measured · when to stop it. Keep it in a simple register; review quarterly.

## 5. Agent governance — the five layers (stage 4–5)
1. **Identity & access** — each agent has its own identity and least-privilege permissions; no human credentials; secrets stored safely.
2. **Policy enforcement** — limits on amounts, data, systems, hours and actions enforced in the system, not only in instructions.
3. **Human-in-the-loop** — approval points set by risk; clear escalation to a named person; humans can override.
4. **Observability & audit** — every action logged with inputs, outputs and rationale; monitoring for errors, overrides and drift.
5. **Intervention & recovery** — kill-switch, rollback/undo procedures, incident playbook, tested in drills.

Quick test for any agent: *What can it do? Who approved that? What did it do yesterday? How do we stop and undo it now?* If any answer is unclear, it is not ready for autonomy.

## 6. Sensitive sectors
Health, finance, education (minors), government, legal: recommend legal/compliance review before any AI touches real records; follow sector-regulator rules; prefer anonymized or synthetic data for pilots.

## 7. Short version for the result (3–5 lines)
Pick from: security basics missing (flag) · data classes to keep out of AI · local data-protection law to verify · human review rule · AI one-pager offer · (stage 4–5) the five layers.
