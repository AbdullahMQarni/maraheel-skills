# Maraheel Rubric — 8 dimensions, levels 0–5, and the stage rule

Use this file to score every assessment. Score from **evidence in the user's own answers**, never from tools they own or from what they hope to do. If there is no evidence for a dimension, score it `?` (unknown) — do not guess.

## How to score a dimension
1. Read the level descriptors from 0 upward.
2. The score is the **highest level whose signs are ALL present** for the business's main way of working (not for one exception, one enthusiastic employee or one pilot).
3. Each score is a **single integer 0–5 or `?`** — never a range like "2–3" in the score line. If they are between two levels, take the **lower** one and note the signs of the next level under "already showing".
4. Write one line of evidence per dimension, quoting the user where possible.
5. If branches/departments differ by 2+ levels, score each separately and use the **main revenue-generating unit** for the stage calculation.

## The 8 dimensions

| Code | Dimension | Arabic | Role in the stage rule |
|---|---|---|---|
| D1 | Strategy & Leadership | الاستراتيجية والقيادة | Readiness (enabler) |
| D2 | Operations & Processes | العمليات والإجراءات | **Core** |
| D3 | People & Culture | الناس والثقافة | Readiness (enabler) |
| D4 | Data | البيانات | **Core** |
| D5 | Technology & Tools | التقنية والأدوات | **Core** |
| D6 | Customer Experience | تجربة العميل | **Core** |
| D7 | Security & Governance | الأمن والحوكمة | Gate for stages 4–5 |
| D8 | AI Adoption | تبنّي الذكاء الاصطناعي | Gate for stages 4–5 (separate AI track) |

---

### D1 — Strategy & Leadership
| L | Signs (all must be true) |
|---|---|
| 0 | No stated direction for technology; decisions are reactive ("we buy when something breaks"). |
| 1 | Owner/leadership agrees digital matters; a few ad-hoc initiatives; no written goals, no owner, no budget line. |
| 2 | Named person accountable for digital work; 1–3 written priorities with a budget (even small); progress discussed occasionally. |
| 3 | Digital goals tied to business goals (revenue, cost, customer); a roadmap reviewed on a schedule; leadership uses data to decide. |
| 4 | Leadership sponsors specific AI use cases with owners, success measures and risk appetite written down. |
| 5 | Leadership governs a portfolio of AI agents/automations as part of the operating model, with board/owner-level oversight and regular review. |

### D2 — Operations & Processes
| L | Signs |
|---|---|
| 0 | Work lives in memory, paper, voice calls; steps differ by person. |
| 1 | Work is recorded digitally (photos, scans, Excel, WhatsApp) but **moves** by hand: copying, chasing, re-typing. |
| 2 | At least the top 1–2 processes (e.g. order→invoice) run through a tool along a set path; status is visible without asking; approvals happen in the tool. |
| 3 | Most core processes are connected end to end (little re-typing between systems); processes are redesigned, not just digitized; exceptions are measured. |
| 4 | AI handles defined steps in core processes (classify, draft, extract, forecast) with a human reviewing; the effect is measured. |
| 5 | AI agents execute multi-step tasks across systems within written limits, with approval points, logs and a way to stop/undo. |

### D3 — People & Culture
| L | Signs |
|---|---|
| 0 | Resistance or fear of tools is common; one person "does the computer stuff". |
| 1 | Staff use basic tools (WhatsApp, Excel) individually; learning is self-taught; no one owns systems. |
| 2 | Named owners for key tools; people are trained on the main process tool; most staff follow the same steps. |
| 3 | Staff suggest and test improvements; digital skills are part of hiring/onboarding; changes are communicated and adopted, not imposed. |
| 4 | Staff are trained on safe AI use; AI usage is open (not hidden); roles are being adjusted around AI support. |
| 5 | People supervise agents as part of their roles (reviewing, approving, correcting); clear accountability for agent outcomes. |

### D4 — Data
| L | Signs |
|---|---|
| 0 | Records mostly on paper or in heads. |
| 1 | Data is digital but scattered: many copies, no single source of truth, unclear owner, little or no backup. |
| 2 | One agreed source of truth for each key record (customers, orders/jobs, invoices); exportable; backed up; access controlled by role. |
| 3 | Data connected across systems; a live dashboard used in decisions; consistent definitions (e.g. one meaning of "active customer"). |
| 4 | Data clean and documented enough for AI: classified by sensitivity, quality checked, permissions defined for AI access. |
| 5 | Data and actions exposed to agents through controlled interfaces (APIs/connectors) with per-agent permissions and full audit logs. |

### D5 — Technology & Tools
| L | Signs |
|---|---|
| 0 | No business tools beyond personal phones. |
| 1 | General tools (WhatsApp, email, Excel/Sheets, maybe basic accounting) used separately. |
| 2 | Purpose tools for core processes in daily use (accounting with e-invoicing where required, POS/booking/CRM/job system); cloud storage. |
| 3 | Core systems integrated (or one platform/ERP actually used end to end); automations between tools; few manual bridges. |
| 4 | AI capabilities embedded in the tools used daily (approved AI assistants, AI features in core systems) under admin control. |
| 5 | Agent platform/connectors in place with identity per agent, environment separation, monitoring and kill-switch. |

> Tool ownership alone never raises D5 above the level of **actual daily use**. An ERP bought but bypassed by Excel is level 1.

### D6 — Customer Experience
| L | Signs |
|---|---|
| 0 | Customers reach the business only in person or by phone; no record of requests. |
| 1 | Customers use WhatsApp/social/phone; replies depend on who is free; customers must ask for status. |
| 2 | Requests logged in one place; standard response flow; customers can get status quickly or receive updates; digital payment accepted. |
| 3 | Self-service (booking, ordering, tracking, payment) online; customer history used to serve them; feedback measured. |
| 4 | AI helps serve customers (drafting answers, routing, personalization) with human review and clear escalation to a person. |
| 5 | Agents resolve defined customer requests end to end within limits, disclose they are AI where required, and hand over to humans. |

### D7 — Security & Governance
| L | Signs |
|---|---|
| 0 | Shared passwords, no backups, anyone sees everything. |
| 1 | Some passwords personal; backups occasional; no written rules; shadow AI unknown. |
| 2 | Personal accounts, MFA on email/finance, regular tested backups, access by role, basic awareness of the local data-protection law. |
| 3 | Written policies (access, data handling, acceptable use incl. AI); vendor/data-location checks; incident steps known. |
| 4 | AI governance: approved tools list, data classification rules for AI, human review defined per use case, AI risks logged. |
| 5 | Agent governance: the five layers in place — identity & access, policy enforcement, human-in-the-loop, observability & audit, intervention & recovery. |

### D8 — AI Adoption
| L | Signs |
|---|---|
| 0 | No AI use known. |
| 1 | Individuals use public AI chat tools on their own (shadow AI), ad hoc, no rules. |
| 2 | AI used openly for drafting/summarizing/research by several people; some simple guidance; no sensitive data in it. |
| 3 | 1–3 defined AI use cases with owners, approved tools and a review step; benefits roughly observed. |
| 4 | AI embedded in core processes with measured results, human review, and sensitive data handled under rules. |
| 5 | Agents delegated real tasks with identity/permissions, approval points, logs, monitoring and recovery. |

---

## The stage rule (apply exactly, show your working in one line)

Let D2, D4, D5, D6 be the core scores. For the calculation treat any core score above 3 as 3.

1. **Base (digital stage 0–3)** = floor of the median of (D2, D4, D5, D6).
   *Median of four = average of the middle two.*
2. **Backbone cap:** Base cannot exceed **min(D2, D4) + 1**. (Process and data are the backbone; tools and customer front-ends cannot carry a business past broken processes or scattered data.)
3. **Stage 4 (AI-enabled)** only if: Base = 3 **and** D8 ≥ 4 **and** D4 ≥ 4 **and** D7 ≥ 3.
4. **Stage 5 (Agentic)** only if: stage-4 conditions **and** D8 = 5 **and** D7 ≥ 4 **and** D5 ≥ 4.
5. Otherwise **Main stage = Base**.

**Reached vs. complete:** a stage is *reached* when the rule gives it; it is *complete* when all four core dimensions are at or above it. Report "stage 2 (reached; data still at 1)" when uneven, and aim the plan at completing the stage before pushing to the next.

**Unknowns:** if a core dimension is `?`, compute with it at 0 and at 3; if the results differ, report the stage as a range ("1–2, depends on X") and name what would settle it.

**Spread:** report min–max of the four core scores. If max − min ≥ 2, call the business **uneven** and name the leading and lagging dimensions.

### Flags (report every one that applies)
- **AI ahead of foundations:** D8 ≥ 2 and D8 > main stage (AI use has outrun the foundations or governance) → data and governance risk; add the AI-safety quick win and name the missing gate (D4, D7 or the core).
- **Shadow AI:** D8 = 1, or staff use AI without the owner's knowledge → add a one-page AI use rule to quick wins.
- **Readiness risk:** D1 ≤ 1 or D3 ≤ 1 → fix ownership/people before buying tools; first step in the plan must address it.
- **Security gap:** D7 ≤ 1 → add MFA + backups + personal accounts to the 30-day quick wins regardless of stage.
- **Tools ahead of process:** D5 − D2 ≥ 2 → "you bought ahead of your process"; plan focuses on adoption, not new purchases.

### Worked examples
- WhatsApp orders copied to Excel, cash/transfer, no dashboard: D2=1, D4=1, D5=1, D6=1 → median 1 → cap 2 → **Stage 1**.
- Accounting + booking system in daily use, data still in many sheets: D2=2, D4=1, D5=2, D6=3 → median 2 → cap min(2,1)+1=2 → **Stage 2**, uneven (D4 lags, D6 leads).
- Bought an ERP last year, but invoicing is the only module used; orders and stock still live in Excel: D5 is scored on daily use, so D5=2 (not 3); D2=1, D4=1, D6=1 → median(1,1,1,2)=1 → **Stage 1**. Say plainly: "the system exists; the work hasn't moved into it yet."
- Strong connected systems and dashboards, staff use ChatGPT freely with customer data, no rules: D2=3, D4=3, D5=3, D6=3, D8=2, D7=1 → **Stage 3**, flags: security gap; AI track at level 2 — next step is governed AI use cases, not agents.

## Score-sheet format (internal, show it in the result in compact form)
```
D1 Strategy 1 · D2 Ops 1 · D3 People 2 · D4 Data 1 · D5 Tools 2 · D6 Customer 2 · D7 Security 1 · D8 AI 1
Base = floor(median(1,1,2,2)) = 1 · cap = min(1,1)+1 = 2 → Stage 1 · Spread 1–2 · Flags: shadow AI, security gap
```
