# Transcript — p06-logistics-ai
date: 2026-12-04 · models: claude-sonnet-5-5
advisor turns: 7 · ended with card: True

## 👤 Owner (tester)

[uploads maraheel-skill.md] ابدأ

## 🤖 Advisor

هلا والله 👋 أنا مستشارك في التحول الرقمي وتحول الأعمال.

بسألك أسئلة بسيطة عن شغلك (حوالي ١٠–١٥ دقيقة)، وبعدها أعطيك مرحلتك، وصورة شاملة من ٨ جوانب، وخطة واضحة للخطوة الجاية.

قبل لا نبدأ، سؤالين بس:
١. في أي دولة/مدينة شغلك؟
٢. بأي لغة تفضل نكمل؟ (وإذا عربي، أي لهجة تريّحك؟)

## 👤 Owner (tester)

Dammam, Saudi Arabia. English is fine.

## 🤖 Advisor

Thanks, Dammam it is, and we'll continue in English.

Round 1 of about 5–7. Two questions:

1. What does your business or organization do, who are your customers, roughly how many people work there, and what's your role?
2. Think of the **last** customer request, order or job you handled. Walk me through it from the first message to the money in the bank. At each step, where was it recorded (WhatsApp, Excel, a system, paper, someone's head)?

Please use anonymized examples, with no customer names, bank details or passwords.

## 👤 Owner (tester)

Last-mile logistics, 180 staff, I'm the COO.

Last order: the customer's booking came in through our API into the TMS, dispatch was optimized automatically, and the driver delivered with proof of delivery in the app. Invoicing then flowed to the ERP automatically, so nothing sits in Excel or WhatsApp.

## 🤖 Advisor

Thank you. That's a well-connected flow, from API booking through to invoicing. I'll test it with a few exceptions, since that's usually where the real picture shows.

Round 2, three questions:

1. **Status and numbers.** Suppose I ask you now, "What's the status of shipment X?" and "What was our on-time delivery and cost per drop last month?" Where would you look, and how long would each take? Who looks at those numbers regularly, and what decision did they change recently?
2. **Exceptions.** Think of the last failed delivery, address problem, customer complaint or invoice dispute. How was it handled and where was it recorded? Is anything done in Excel or WhatsApp because the TMS or ERP doesn't cover it?
3. **AI.** Does anyone in the company use AI tools such as ChatGPT, Gemini or Copilot, or does a system use AI features, for example dispatch optimization or document extraction? What is it used for, and what kind of data goes into it?

## 👤 Owner (tester)

1. Both are real-time. Shipment status is a lookup in the TMS, and on-time delivery and cost per drop are on our BI dashboards, which we review daily. I don't have a specific recent decision to quote, but dispatch uses those numbers.

2. Exceptions are handled in the TMS, and dispatchers now focus on reviewing them. Our two big pain points are peak season capacity and document handling at customs.

3. Yes. We have an approved AI assistant for staff, and an ETA prediction model runs in production, where human dispatchers can override it. AI document extraction gets spot checks. Our data is classified, and AI access is permissioned by data class.

## 🤖 Advisor

Thanks. That points to a mature setup. One thing I'll come back to: the dashboards are reviewed daily, but you couldn't name a decision they changed recently. That affects how I score data and leadership, so keep an example in mind if one comes up.

Round 3, three questions:

1. **Customers.** How do your customers track shipments and get updates? Do they have a self-service portal, API tracking or proactive notifications, or do they call or message you? Do you measure customer feedback? Is any AI involved in serving them, such as drafting replies or routing, and is there a clear handover to a person?
2. **Security and AI governance.**
   - Does everyone have a personal login with 2-step verification on email, finance and admin accounts?
   - Are backups tested by actually restoring one?
   - Is there a written AI policy, an approved-tools list, a log of AI risks, and an owner for each AI use case?
   - Do the ETA model and the extraction tool have a measured effect against a baseline? For example, ETA accuracy before and after, or the extraction error rate found in spot checks.
3. **Capacity and budget.** Who drives digital and AI work, such as a transformation office, an IT head or you? How many hours a week can they give it? Is the budget realistic at the level of monthly subscriptions, implementation projects, or larger multi-quarter programs? You can also say you'd rather not share it.

## 👤 Owner (tester)

1. Customers track live and get proactive notifications. We also have chat with handover to human agents. I'm not sure offhand how we measure feedback beyond our daily on-time delivery review.

2. Everyone has a personal login, with SSO and MFA on all systems. Backups run with a restore test every quarter. We have an approved tools list, policies, a risk register, and a register of AI use cases reviewed quarterly. I don't have the baseline numbers for the ETA model or extraction error rates in front of me.

3. We have a data team of 4, and budget is allocated per business case. I'm not sure of the exact weekly hours, but leadership wants to explore autonomous agents, so there's appetite.

## 🤖 Advisor

Thanks. The security and governance answers are clear and specific. Two gaps remain that will decide how I score AI and customer experience. One is the measured effect of your AI use cases, and the other is customer feedback. I can mark both as unknown for now, so please don't guess.

Round 4, three questions:

1. **Agents and autonomy.** Does anything in your operation act on its own today? Examples are auto-dispatch, automatic customer messages, auto-approved invoices or customs filings. If so, what is it allowed to do and who approves it? Are its actions logged, and is there a way to stop or undo it? What would leadership want agents to do first?
2. **Baselines.** Give me whatever you know roughly, and say "unknown" for the rest:
   - How many hours a week go into manual work such as peak-season rostering, customs paperwork or exception chasing?
   - Typical time from delivery to invoice.
   - Days after month-end until you know your real numbers.
   - How often failed deliveries or invoice errors happen.
3. **Ownership and people.** Who owns the AI and data agenda at executive level? How did operations teams such as dispatchers and drivers react to AI-supported dispatch, and has it changed their roles? Is there a digital strategy with goals, owners and a budget line?

## 👤 Owner (tester)

1. No autonomous agents yet. Dispatch is optimized, but humans can override it, and AI document extraction gets spot checks. Leadership wants to explore agents, though I can't say yet what they'd do first. Customs paperwork and peak-season capacity are our pain points, so those are likely candidates.

2. I don't have those numbers in front of me, so mark them all unknown: manual hours per week, delivery-to-invoice time, days to month-end close, and failure or error rates. Invoicing flows to the ERP automatically, so I'd guess it's quick.

3. I own it as COO, with the data team of 4 doing the work. Dispatchers now focus on reviewing exceptions, and staff are trained on safe AI use. I'm not sure how they reacted at first. We fund things per business case, and I can't say whether there's a formal digital strategy with a budget line.

## 🤖 Advisor

I think I have enough. Do you want the result?

**Recap:**
- You run last-mile logistics with 180 staff and are the COO. Booking through to invoicing is connected, with real-time status and BI dashboards used daily. AI is governed, with an approved tools list, a risk register, a use-case register and quarterly restore tests.
- Several things are unknown: baseline numbers, measured AI results, customer feedback, and whether there is a formal digital strategy. Leadership wants to explore agents, and the likely candidates are customs paperwork and peak-season capacity.

The unknowns will show up in the result as "unknown", and some scores will be conservative. I'll also list the quick measurements that would settle them. If I've got anything wrong, correct me now and I'll re-score. Otherwise, say "yes" and I'll send the full result with your stage, the 360° view, the plan and a progress card.

## 👤 Owner (tester)

Yes, the recap is accurate. Please send me the full result.

## 🤖 Advisor

# Your Maraheel result

## (a) Your stage

**Stage 3: Digital Transformation (reached; customer experience not yet complete).** Work is redesigned around digital capability and live data. Stage 4 is within reach but not yet confirmed.

```
D1 Strategy 2 · D2 Ops 3 · D3 People 3 · D4 Data 3 · D5 Tools 4 · D6 Customer 2 · D7 Security 4 · D8 AI 3
Base = floor(median(3,3,3,2)) = 3 (D5 counted as 3) · cap = min(3,3)+1 = 4 → Stage 3
Stage-4 gate: D8 = 3 (needs 4), D4 = 3 (needs 4) → not met · Spread 2–4 (uneven) · Flags: none
```

**Evidence from your answers:**
- "Booking came in through our API into the TMS, dispatch optimized automatically, invoicing flowed to the ERP, nothing in Excel or WhatsApp." Connected end to end.
- "Status is real-time, and on-time delivery and cost per drop are on BI dashboards reviewed daily." Live data is in use.
- "Dispatchers now focus on reviewing exceptions." The work was redesigned, not just digitized.
- "Approved AI assistant, ETA model in production with human override, SSO and MFA, quarterly restore test, AI use-case register." This is strong governance.

**Already showing stage 4 signs:** AI embedded in daily tools, data classified with AI access permissioned by data class, and a use-case register with a risk log.

**Uneven:** Tools lead (D5 = 4) and customer experience lags (D6 = 2). The D6 score is cautious. You have live tracking, proactive notices and chat with human handover, but you couldn't confirm that you measure customer feedback. It becomes a 3 once you do. It doesn't change your stage either way.

**What stands between you and stage 4:**
1. **Measured AI results (D8).** Stage 4 needs a measured effect against a baseline, and you couldn't give me the ETA or extraction numbers.
2. **Data quality checks (D4).** Classification and permissions are in place. Documented quality checks are the missing piece.

Both are about measurement and documentation, not new technology.

**Honest note:** Stages 1–3 are a recognized distinction. Stages 4–5 are an analytical classification, not a formal maturity model, and the field moves fast. This is a map, not a certificate.

## (b) 360° view

- **D1 Strategy & Leadership: 2.** You own it as COO and funding is per business case. A formal digital strategy and budget line is unconfirmed, and no recent dashboard-driven decision came to mind.
- **D2 Operations: 3.** Connected, with exceptions handled in the TMS. Customs paperwork and peak capacity are the pain points.
- **D3 People & Culture: 3.** Staff are trained on safe AI use and dispatcher roles have shifted to review. How the team reacted at first is unknown.
- **D4 Data: 3.** Real-time, classified and permissioned. Quality checks and consistent definitions still need documenting.
- **D5 Technology: 4.** TMS, ERP, BI, API and SSO are integrated, with AI embedded under admin control.
- **D6 Customer: 2.** Live tracking, notifications and chat with handover are in place. Feedback measurement is unconfirmed.
- **D7 Security & Governance: 4.** Personal logins, SSO and MFA, tested restores, an approved tools list, a risk register and an AI use-case register. I couldn't confirm vendor and data-location checks or incident steps.
- **D8 AI Adoption: 3.** Defined use cases with owners, review steps and approved tools. Measured benefits are unknown.

## (c) Plan to the next stage

**Cost of standing still:** I can't calculate it. You didn't have the manual hours, cycle time, close time or error rates, and I won't invent them. Measuring them is quick win 1.

**Steps in priority order** (completing stage 3, then preparing stage 4):

| # | Step | Owner | Moves |
|---|---|---|---|
| 1 | **Baseline pack.** Record ETA accuracy, dispatcher override rate, extraction error rate (from spot checks), customs-document turnaround, first-attempt delivery rate, delivery-to-invoice time, month-end close days and peak-season capacity shortfall. | Data team lead | D4, D8, D1 |
| 2 | **Written outcomes and roadmap.** Set 2–3 business outcomes tied to KPIs, such as peak capacity or customs turnaround. Add a digital and AI roadmap with a budget line and a monthly "decision the dashboard changed" log. | COO | D1 |
| 3 | **Customer feedback loop.** Capture one question after delivery for key accounts, plus a periodic account review, and report it next to on-time delivery. | Customer operations lead | D6 |
| 4 | **Data readiness.** Document definitions and quality checks for key fields, starting with customs and shipment data. | Data team | D4 → 4 |
| 5 | **Make AI results official.** Report the ETA and extraction results against baseline, then decide to scale, tune or stop each. | Use-case owners | D8 → 4 |
| 6 | **Prepare for agents.** Inventory every automation that acts on its own. Write a risk appetite listing what an agent may never do without human approval. Pick one bounded candidate to run in shadow mode, such as a customs-document completeness check that flags gaps for a human. | COO, governance owner, data team | D7, D8 |

**30/60/90 days**

| When | Focus | Done when |
|---|---|---|
| Days 1–30 | Steps 1 and 2 started. Automation inventory and risk appetite written. | Baseline numbers exist. The risk appetite is signed off. |
| Days 31–60 | Steps 3 and 4. First AI results reported. | A feedback score is reported. Data quality checks are documented. |
| Days 61–90 | Steps 5 and 6. Gate review for stage 4. | A scale, tune or stop decision is made per use case. A shadow-mode agent candidate is chosen. |

**30-day quick wins:**
1. Pull the baseline numbers, using existing TMS, ERP and BI data (tier 1).
2. Write the agent risk appetite and automation inventory.
3. Confirm the open D7 items: vendor and data-location checks for AI and cloud tools, and a written incident procedure.

**Budget options:**
- **Tier 1 (existing):** BI dashboards, TMS and ERP exports, and a spreadsheet for the baseline pack.
- **Tier 2:** feedback capture in your existing CRM or helpdesk, plus AI features inside current systems.
- **Tier 3:** an agent platform, connectors and monitoring. Only after steps 1–5, and with a business case.

**People side:**
- You sponsor. Name champions in dispatch, customs and customer service.
- Treat the dispatcher override rate as feedback to improve the model, not as a verdict on dispatchers.
- Share the baseline numbers with the team. Hold a short monthly adoption check-in.
- Before committing, confirm how many weekly hours the data team of 4 can give this. I couldn't size the plan to real capacity.

**What NOT to do yet:**
- Don't let agents file customs declarations, approve invoices or move money. These are irreversible and high-impact.
- Don't run several agent pilots at once.
- Don't sign an agent platform contract before the five governance layers and risk appetite are written.
- Don't add more AI tools before the current ones have measured results.

**How you'll know it worked:**
- ETA accuracy and override rate are reported monthly against baseline.
- Extraction error rate from spot checks is logged and trending.
- A customer feedback score appears next to on-time delivery.
- You can name one recent decision the dashboard changed, every month.

## (d) Risks and governance

Your governance base is strong. Points to cover:
- **Sensitive data in customs and shipment documents.** Consignee IDs, addresses and commercial values should stay under your data classes. Check the transfer rules for any AI tool hosted outside the Kingdom with SDAIA under the Personal Data Protection Law, and verify the current rule.
- **Driver data.** Location and performance tracking is employee personal data. Verify the handling rules.
- **Customs and e-invoicing.** Confirm current requirements with the customs and tax authority (in Saudi Arabia, ZATCA, verify) and that your ERP invoicing is listed as compliant.
- **Cybersecurity.** The National Cybersecurity Authority controls are a good reference. Verify whether they apply to you or your customers.
- **AI guidance.** SDAIA publishes AI ethics and generative-AI guidance. Verify the current versions.
- **ETA model drift.** Peak season can degrade accuracy, so monitor it monthly.
- **Before any agent:** the five layers (identity and access, policy enforcement, human approval points, logging and audit, kill-switch and recovery). The quick test for each agent is: what can it do, who approved that, what did it do yesterday, and how do we stop and undo it now?

## (e) Beyond digital

Questions to explore, not promises:
- **Data-enabled service:** would key customers value a delivery-performance or ETA feed for their own shipments? It needs clean data and customer consent. Test it by asking 5–10 key accounts.
- **Capacity reuse or platform:** could a vetted partner or driver network absorb your peak-season demand, or could spare capacity serve others off-peak? Check licensing and regulation first, and pilot with 2–3 partners.

## (f) Close

Save this card. Next time, paste it and write "I'm back" and I'll measure your progress.

```
MARAHEEL-CARD v2
date: 2026-12-04
region: Dammam, Saudi Arabia | lang: English
size: medium | sector: last-mile logistics (180 staff)
scores: D1=2 D2=3 D3=3 D4=3 D5=4 D6=2 D7=4 D8=3
stage: 3 | base: 3 | spread: 2-4
flags: none
baseline: hours_copying=?/wk; cycle_time=?; first_reply=?; errors=?; report_lag=?
budget: per business case (tier 2-3) | capacity: ? hrs/wk (data team of 4) | driver: COO
plan:
  1. Baseline pack (ETA accuracy, override rate, extraction errors, customs turnaround, delivery-to-invoice, close days) — owner: data team lead — by: 2027-01-15 — status:todo
  2. Written outcomes, roadmap, budget line, decision log — owner: COO — by: 2027-02-03 — status:todo
  3. Customer feedback loop — owner: customer ops lead — by: 2027-02-03 — status:todo
  4. Data quality checks and definitions documented — owner: data team — by: 2027-02-03 — status:todo
  5. AI results vs baseline, scale/tune/stop decisions — owner: use-case owners — by: 2027-03-04 — status:todo
  6. Agent readiness: inventory, risk appetite, one shadow-mode candidate — owner: COO + governance owner — by: 2027-03-04 — status:todo
quick_wins:
  - Pull baseline numbers from existing systems — status:todo
  - Write agent risk appetite and automation inventory — status:todo
  - Confirm vendor/data-location checks and incident procedure — status:todo
checks:
  - ETA accuracy and override rate reported monthly vs baseline
  - Extraction error rate logged from spot checks
  - Customer feedback score reported next to on-time delivery
  - One named dashboard-driven decision per month
next_review: 2027-03-04
```

**Next steps:** I can go deeper on any step, draft a one-page checklist, draft your agent risk appetite, or prepare a handoff summary for your team or a vendor. I can also work through the customs-document use case in detail, since that looks like your strongest first candidate.

For a deeper free check, visit https://digitalage.sa/assessment

*من العصر الرقمي — digitalage.sa*
