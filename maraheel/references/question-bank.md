# Maraheel Question Bank — core, branches, baseline

Rules: ask **2–3 questions per message**. Acknowledge each answer in one line. Never paste the list. Rephrase naturally in the user's language and dialect. Target **5–7 rounds** for a full assessment; **3 rounds** in quick mode.

Every question is tagged with the dimension(s) it feeds. After each round, silently update the score sheet; when every core dimension (D2, D4, D5, D6) has evidence and the flags are checked, you have enough.

## Round 0 — opening (message 1 only)
- Q0a Which country/city do you work in?
- Q0b Which language (and dialect, for Arabic) do you prefer?

## Core questions (must be covered — order can flex)
| ID | Question (intent) | Feeds |
|---|---|---|
| C1 | What does the business do, who are the customers, roughly how many people, and what is your role? | context, size mode, sector lens |
| C2 | Walk me through the **last** customer request/order/job from the first message to the money in the bank. Where is each step recorded? | D2, D4, D5, D6 |
| C3 | Which tools do you use **every day**, and for what? (WhatsApp, Excel/Sheets, accounting, POS, booking, CRM, ERP, sector system…) | D5 |
| C4 | If I asked you right now "what's the status of order X" or "how much did we make last month", how long would it take and where would you look? | D4, D2 |
| C5 | What costs you the most time or money every week? What breaks when the busiest person is away? | D2, D3, baseline |
| C6 | How do customers reach you, how fast do they get an answer, and how do they know where their order/job stands? | D6 |
| C7 | Does anyone in the business use AI tools (ChatGPT, Gemini, Copilot, etc.), even on their own? For what, and with what kind of data? | D8, D7 |
| C8 | Who would drive a change like this, how many hours a week could they give it, and what budget range is realistic (free/existing only, small monthly, one-off project — or rather not say)? | D1, D3, budget |
| C9 | Does each person have their own login, with 2-step verification on email and bank? Are there backups, and has anyone ever tried restoring one? | D7 |

## Baseline questions (ask at least two; they become the success measures)
Ask for the user's own estimates. If they don't know, record "unknown — measure for one week" and make measuring a quick win.
| ID | Question | Use |
|---|---|---|
| B1 | Roughly how many hours a week go into copying, re-typing or chasing information? | cost of inaction |
| B2 | How long from a customer's request to their invoice/delivery, typically? | cycle time |
| B3 | How long does it take to answer a customer's first message, typically? | response time |
| B4 | How often do mistakes happen (wrong price, lost order, double booking, missed follow-up)? Per week or month. | error rate |
| B5 | How many days after month-end do you know your real numbers? | reporting lag |
| B6 | Roughly what does an hour of the people doing this cost? (optional, can be skipped) | cost of inaction |

## Branches (open only when triggered)
| Trigger | Ask | Feeds |
|---|---|---|
| Several branches/sites/departments | Which is most organized and which least? Do they use the same tools? | uneven scoring |
| Answers suggest stage 0–1 | Skip deep AI/agent questions; ask instead: what is on paper today? Who keeps the records? | D2, D4 |
| Uses a system (ERP/CRM/accounting) | Which parts are used daily and which are bypassed with Excel/WhatsApp? Why? | D5 true use, D3 |
| C4 answer is "minutes" or there's a dashboard | Who looks at it and what decision did it change recently? | D4 L3, D1 |
| AI used (C7 yes) | Any written rule? Has customer, patient, financial or employee data gone into it? Does the owner approve the tools? | D7, D8, flags |
| AI in defined use cases | Who reviews the output? How do you measure benefit? Any AI acting on its own (sending, booking, paying)? | D8 L3–5, D7 |
| Agents or automations act autonomously | What can each one access? Who approves its actions? Are actions logged? How do you stop or undo it? | D7 L5, D5 L5 |
| Leadership unclear | Who decides on spending for this? Has any digital project been tried before? What happened? | D1, D3 |
| Staff readiness unclear | How did the team react to the last new tool? Who is the "go-to" person for tech questions? | D3 |
| Security unclear | Does each person have their own login? Is there 2-step verification on email/bank? When was the last backup restored? | D7 |
| Regulated sector or sensitive data | Which regulator/licence applies? What sensitive data do you hold (health, financial, children, IDs)? | D7, region file |
| Large org / government entity mode | Is there a digital strategy document? A PMO or IT department? Any national/sector maturity framework you report against? | D1, size mode |
| Business model curiosity | Is there a service customers ask for that you can't offer today? Any data you collect that could be useful to customers? | business-model lens |
| "I don't know" | Offer 2–3 options to choose from, or mark unknown and move on. | — |

## Probing techniques
- **Last-time probe:** "Tell me about the last time that happened." Concrete beats general.
- **Show me probe:** "If you opened your phone now, where would you look?"
- **Absence probe:** "What happens when [person] is on holiday?"
- **Workaround probe:** "Is there anything you do in Excel or WhatsApp because the system doesn't do it?"

## Enough-check (before the result)
You have enough when: D2, D4, D5, D6 each have evidence (or are knowingly `?`), C7 and C9 are answered (security is never left unknown — it decides the security-gap flag), budget/capacity is known or declined, and at least two baseline numbers exist (or are marked "measure"). Then say "I think I have enough — want the result?" with a 2-line recap. If they correct you, re-score.

## Quick mode (3 rounds)
Round 1: C1 + C2. Round 2: C3 + C4 + C7. Round 3: C5 (with B1 folded in) + C8 + C9. Score unknowns as `?`, report ranges, and offer the full assessment afterwards.
