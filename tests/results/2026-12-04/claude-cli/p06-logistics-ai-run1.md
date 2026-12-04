# Transcript — p06-logistics-ai
date: 2026-12-04 · models: claude-sonnet-5-5
advisor turns: 7 · ended with card: True

## 👤 Owner (tester)

[uploads maraheel-skill.md] ابدأ

## 🤖 Advisor

هلا والله 👋 أنا مستشارك في التحول الرقمي وتحول الأعمال.

بسألك أسئلة بسيطة عن شغلك (حوالي ١٠–١٥ دقيقة)، وبعدها أعطيك مرحلتك، وصورة شاملة، وخطة واضحة للخطوة الجاية.

قبل لا نبدأ:
١. في أي دولة/مدينة شغلك؟
٢. بأي لغة تفضل نكمل؟ (وإذا عربي، أي لهجة تريحك؟)

## 👤 Owner (tester)

Hi! We're in Dammam, Saudi Arabia. English is fine for me.

## 🤖 Advisor

Thanks, Dammam it is, and we'll continue in English. 👍

I'll keep the questions simple and ask a few at a time. One note: please use anonymized examples (no customer names, bank details or passwords).

Let's start with the basics:

1. **What does your business or organization do, and who are your customers?**
2. **Roughly how many people work there, and what's your role?**
3. **Walk me through the last customer order, job or request.** Take it from the first message to the money in the bank. Where did each step get recorded (WhatsApp, Excel, a system, paper)?

## 👤 Owner (tester)

We do last-mile logistics, delivering for businesses (mostly e-commerce and retail) in the Eastern Province. We have 180 staff, and I'm the COO.

For a typical order, the booking comes in through our API or customer portal straight into our TMS. Dispatch is optimized automatically, and drivers use an app with proof of delivery. Invoicing then flows to the ERP automatically. I don't have the payment-collection details in front of me, but that's tracked in the ERP too.

## 🤖 Advisor

Thanks, that's a clear picture. A connected flow from booking through dispatch, POD and invoicing is a strong foundation. At 180 staff I'll treat you as a medium-sized organization and ask about departments separately where it matters.

A few questions to see how it works in daily practice, beyond how it's designed:

1. **Exceptions and workarounds:** Think of the last failed delivery, a customer dispute, or a COD (cash on delivery) reconciliation. Where did it get handled? Is anything done in Excel, WhatsApp or phone calls because the TMS or ERP doesn't cover it?
2. **Live numbers:** If I asked you right now for "on-time delivery rate last week" and "margin per customer last month", how long would it take and where would you look? Is there a dashboard, and what decision has it changed recently?
3. **Customer visibility:** How do your e-commerce customers and their end recipients track a shipment? Do they get automatic updates, or do they call or message you for status?

## 👤 Owner (tester)

On exceptions, I don't have the details of the last failed delivery or COD reconciliation in front of me. Our peak pain points are peak-season capacity and document handling at customs.

On numbers, everything is real-time in BI dashboards on top of our data warehouse, and we review on-time delivery daily. I'm not sure how fast we could pull margin per customer.

On visibility, customers track shipments live and get proactive notifications. We also have chat with handover to agents when someone needs a person.

## 🤖 Advisor

Thanks. Daily on-time reviews from live dashboards and proactive tracking with human handover are real signs of maturity. I'll note exceptions, COD reconciliation and margin per customer as "not yet confirmed" rather than guess. If someone on your team can give you a recent example of each, it would sharpen the picture.

Next round:

1. **Customs documents:** What does that process look like? Who handles the documents (invoices, declarations, certificates), and how does the information get into your systems: typed by hand, scanned, or extracted automatically? Roughly how many people-hours a week go into it?
2. **AI use:** Does anyone in the company use AI tools (ChatGPT, Gemini, Copilot and so on), even on their own? For what, and with what kind of data? Is the dispatch optimization or the customer chat built on AI or machine learning, or is it rule-based?
3. **Security basics:** Does each person have their own login, with 2-step verification on email and finance systems? Are backups in place, and has anyone ever tested a restore?

## 👤 Owner (tester)

On customs, we use AI document extraction with spot checks by staff. I don't have the weekly people-hours handy, but it's one of our main pain points.

On AI, we have an approved AI assistant for staff. We also have an ETA prediction model in production, and human dispatchers can override it. Our data is classified and permissions are defined for what AI can access.

On security basics, I'm not sure about the details like 2-step verification or restore testing. I'd have to check with IT. We do have policies, an approved tools list and a risk register.

## 🤖 Advisor

Thanks. An approved AI assistant, a production ETA model with dispatcher override, data classification and AI-specific permissions, and a risk register all point to a mature setup. I'll score what you've told me, but I won't count anything as proven until there's evidence of how it works in practice. On security, 2-step verification and restore testing are unknown to me, and they affect the result. Could you ask IT for a yes/no on three things: personal logins for all staff, 2-step verification on email and finance systems, and a restore test within the last 6 months? A "don't know" from IT is also a useful answer.

Next round:

1. **Measured results:** For the ETA model and the customs extraction, do you track results against a pre-AI baseline (ETA accuracy, extraction error rate, hours saved)? Is any AI or automation allowed to act on its own, for example sending customer messages, rebooking, approving or paying, or is a human always in the loop?
2. **Baseline numbers (rough estimates are fine):** Pick any two or three:
   - Hours a week spent on customs documents.
   - Days after month-end until you know your real numbers.
   - Typical time to first reply when a customer needs a person.
   - How often mistakes happen (wrong charge, lost shipment, missed delivery window).
3. **Capacity and budget:** Who would drive further improvement work, and how many hours a week could they give it? Is the budget realistic at existing-tools-only, a small monthly spend, or a larger project? You can also skip the budget question.

## 👤 Owner (tester)

On measured results, I don't have the numbers on baselines for the ETA model or the extraction error rate. A human is always in the loop. The dispatchers override the ETA model, and the document extraction gets spot checks. We have no autonomous agents yet, though leadership wants to explore that.

I don't have solid baseline numbers on hours, month-end close or reply times, so I'd rather not guess.

On capacity, we have a data team of 4. Budget is set per business case, so it depends on the case.

## 🤖 Advisor

Thanks. Not guessing is the right call, and I'll mark those items "to measure" rather than invent numbers.

**My recap:**
- You run last-mile logistics in the Eastern Province with 180 staff. Your booking, dispatch, POD, invoicing and BI layers are connected. Customers get live tracking with human handover. AI is in production (ETA prediction, customs extraction, a staff assistant) with human review, plus a written policy, data classification and a risk register.
- **Still unconfirmed:** security basics (2-step verification, restore testing), whether AI results are measured against a baseline, how exceptions and COD reconciliation are handled in practice, margin per customer, and all of your baseline numbers.

I think I have enough to give you the result. The unknowns mean parts of it will be a range, and I'll name what would settle each one. If IT can answer the three security yes/no items first, the result gets sharper, since security decides whether AI-related stages count.

**Do you want the result now, with ranges, or would you rather check with IT first?**

## 👤 Owner (tester)

Yes, give me the result now with the ranges. I'll check with IT on the three security items and get back to you.

## 🤖 Advisor

# Your Maraheel result: last-mile logistics, Dammam

This is scored from your description, not from an audit. Where you said "I'm not sure" I marked it unknown rather than guess.

## (a) Your stage

**Stage 3: Digital Transformation.** Work is redesigned around connected systems and live data.

```
D1 Strategy 3 · D2 Ops 3 · D3 People ? · D4 Data 3 (3–4) · D5 Tools 3 (showing 4) · D6 Customer 3 · D7 Security ? · D8 AI 3
Base = floor(median(3,3,3,3)) = 3 · cap = min(3,3)+1 = 4 → Stage 3 · Spread 3–3
```

**Evidence from your answers:**
- Booking comes in through API or portal straight into the TMS. Dispatch is optimized automatically, drivers use an app with POD, and invoicing flows to the ERP.
- On-time delivery is reviewed daily from live BI dashboards on a data warehouse.
- Customers track live and get proactive notifications, with chat handing over to agents.
- You have an approved AI assistant, an ETA model with dispatcher override, and AI document extraction with spot checks.

**How firm is this?** Stage 3 holds even if one core dimension turns out weaker than described. It drops to stage 2 only if two of them do. The usual candidates are exception handling and COD, which I couldn't confirm.

**Already showing stage 4 signs:** AI inside core processes with human review, data classified with AI permissions, an approved tools list, and a risk register.

**Stage 4 gap check:**

| Condition | Status |
|---|---|
| Base = 3 | Met |
| D8 ≥ 4 (AI in core work with *measured* results) | Not yet. No baselines for ETA or extraction |
| D4 ≥ 4 (data quality checked and documented for AI) | Possible. Not confirmed |
| D7 ≥ 3 | Pending your IT answers |

**Flags:**
- **Security gap (conditional):** if 2-step verification, personal logins or tested backups are missing, D7 drops to 1. The 30-day quick wins then include fixing them.
- **Not triggered:** AI ahead of foundations, shadow AI (not indicated, though I can't rule out unapproved use), and tools ahead of process.

**Honest note:** stages 1–3 are a recognized distinction (digitization, digitalization, digital transformation). Stages 4–5 are an analytical classification, not a formal maturity model. This is a map, not a certificate.

## (b) 360° view

| Dimension | Score | Summary |
|---|---|---|
| Strategy & Leadership | 3 | Daily KPI review, budgets set by business case, appetite to explore agents. Written success measures per AI use case are missing, which keeps this below 4. |
| Operations | 3 | Booking to dispatch to POD to invoice is connected. Customs documents are your main pain. I couldn't confirm whether failed deliveries and COD exceptions are measured. |
| People & Culture | ? | No direct evidence beyond dispatcher overrides and staff spot checks. Probably 2–3. I'd want to know about AI training and adoption in peak season. |
| Data | 3 (3–4) | Warehouse plus BI used daily, and data classified with AI permissions. "Not sure how fast margin per customer" suggests definitions or cost allocation may not be settled. |
| Technology | 3 (showing 4) | TMS, ERP, API, portal, driver app and BI are in daily use. An approved AI assistant and an ML model are embedded. |
| Customer | 3 | Live tracking, proactive notifications, self-service, chat with human handover. Feedback measurement is unconfirmed. |
| Security & Governance | ? | Strong on paper (policies, approved tools, classification, risk register). The basics are unverified. Score is 1 if they're missing, 3–4 if confirmed. |
| AI | 3 (provisional) | Staff assistant, ETA model, extraction, humans always in the loop, no agents. No baselines, so benefit is unproven. |

**AI track:** level 3, in line with your main stage. AI has not outrun your foundations.

## (c) Plan: toward stage 4 (AI-enabled)

**Cost of standing still:** I can't estimate it because you have no baseline numbers, and I won't invent any. Measuring them is quick win #2.

**Steps, in order:**
1. **Verify the security basics** (IT lead, 2 weeks). This moves D7.
2. **Baseline and measurement sprint** (data team lead + ops managers, 4 weeks). Record ETA accuracy and override rate, extraction error rate from spot checks, weekly customs hours, first-reply time and month-end lag. This moves D8 and D1.
3. **Data readiness to level 4** (data team, days 30–60). Document the key definitions (on-time, margin per customer, active customer), add quality checks, and use "margin per customer" as the test case. This moves D4.
4. **Turn the existing AI into governed, measured use cases** (business owner for each, days 30–90). Give each an owner, targets, a review rule (for example by extraction confidence) and a scale-or-stop decision. Customs extraction goes first because it's your stated pain. Then score peak-season volume and capacity forecasting as the second candidate using the prioritization method. This moves D8.
5. **Prepare for agents without deploying them** (COO + IT/governance, by day 90). List every automation that acts on its own, write down which actions an agent may never take without human approval, and design the stop-and-undo procedure. This moves D7 toward 4.

**Capacity check:** steps 2–4 all land on your data team of 4. I don't know how many hours a week they can give. Please confirm, and run these one at a time rather than compressing dates.

**30/60/90 roadmap:**

| When | Focus | Owner | Done when |
|---|---|---|---|
| Days 1–30 | Security check; baseline sprint; margin-per-customer test | IT lead; data team lead | IT gives 3/3 answers; baselines recorded; you know how long margin per customer takes |
| Days 31–60 | Data definitions and quality checks; customs extraction as formal use case | Data team; customs/ops owner | Definitions documented; extraction has an owner, targets and a review rule |
| Days 61–90 | Scale/stop decision on customs extraction; forecasting candidate scoped; agent-readiness prep | COO sponsor; use-case owners | Decision made on evidence; automation inventory and risk appetite written |

**30-day quick wins (existing tools only):**
- Get the three IT answers and fix any "no".
- Log spot-check results and dispatcher overrides in one place (this becomes your measurement data).
- Pull "margin per customer, last month" and note how long it takes and which definitions disagree.

**Budget options:** your budget is set per business case, so here is how I'd tier it.
- **Tier 1 (existing tools):** your BI, warehouse and TMS logs, plus a spot-check log. Measurement needs little or no new spend.
- **Tier 2 (small subscriptions):** AI features embedded in tools you already use, or admin-controlled plans of your approved assistant.
- **Tier 3 (larger or custom):** better extraction, forecasting, or agent infrastructure. Build the business case after step 2 gives you baselines.

For extraction, pilot any option on your real Arabic and English customs documents before committing. Verify price, data location and local requirements.

**People side:**
- You sponsor it as COO. Name one champion each in dispatch, customs and customer service.
- Treat dispatcher overrides and spot checks as valued expertise. Their corrections are the feedback that improves the models.
- Tell staff plainly what AI will and won't do to their jobs, especially before agents come up.
- Train on safe AI use, and schedule it outside peak season.

**What NOT to do yet:**
- Don't deploy autonomous agents (customs submissions, rebooking, refunds, payments). Stage 4 evidence comes first, and agents need the five governance layers.
- Don't add more AI tools until the existing two are measured.
- Don't remove human spot checks because early results look good. Customs errors can carry legal and financial consequences.
- Don't build custom models if an embedded feature does the job.

**How you'll know it worked:**
- You can state ETA accuracy, extraction error rate and weekly customs hours from a dashboard, not from memory.
- Margin per customer comes out under an agreed definition, quickly and consistently.
- Customs extraction has a named owner, a measured effect and a scale-or-stop decision.

## (d) Risks and governance

- **Security basics:** personal logins, 2-step verification on email, finance and ERP/TMS admin, and a restore test at least quarterly. Your IT check will settle this.
- **Personal data:** your systems hold recipient names, phone numbers and addresses. Check with SDAIA (under PDPL) how sending that data to AI tools hosted abroad is treated. Confirm your approved assistant's data terms and location.
- **Customs and e-invoicing:** verify current customs requirements and e-invoicing integration status with the relevant authority (ZATCA). Also confirm your ERP's invoicing is on its compliance list.
- **Human review:** define the review rule per use case (for example by confidence level), and log failure modes in the risk register. Check that the customer chat discloses when someone is dealing with AI, if it uses AI.
- **Before agents:** every agent needs its own identity, enforced limits, approval points, full logs and a tested kill-switch. Ask four questions of each: what can it do, who approved that, what did it do yesterday, how do we stop and undo it?
- **Cybersecurity frameworks:** if you serve government or critical-sector customers, ask whether NCA controls apply to you.

## (e) Beyond digital

- **Data-enabled service:** you hold delivery data merchants may value, such as success rate by area and time slot, and failed-delivery reasons. A merchant-facing performance report could be a paid or premium service.
- **Requires:** consistent definitions (step 3), plus consent and contract terms under PDPL.
- **Test first:** show a sample report to five merchants and ask what they'd pay or change.
- **Second idea to explore:** your peak-capacity pain could turn into a partner-driver network or shared capacity with other fleets.

## (f) Progress card

Save this card. Next time, paste it and write "I'm back" and I'll measure your progress. Bring the IT answers and any baseline numbers you've collected.

```
MARAHEEL-CARD v2
date: 2026-12-04
region: Dammam, Saudi Arabia | lang: English
size: medium | sector: last-mile logistics (e-commerce & retail, Eastern Province)
scores: D1=3 D2=3 D3=? D4=3 D5=3 D6=3 D7=? D8=3
stage: 3 | base: 3 | spread: 3-3
flags: security gap (conditional, pending IT check)
baseline: hours_copying=?/wk; cycle_time=?; first_reply=?; errors=?; report_lag=?; customs_hours=?/wk; eta_accuracy=?; extraction_error=?
budget: per business case | capacity: data team of 4 (hours/wk ?) | driver: COO sponsor + data team
plan:
  1. Verify security basics (personal logins, 2SV, restore test) — owner:IT lead — by:2026-12-18 — status:todo
  2. Baseline sprint (ETA, extraction, customs hours, reply time, month-end lag) — owner:data team lead + ops — by:2027-01-03 — status:todo
  3. Data readiness: definitions, quality checks, margin-per-customer test — owner:data team — by:2027-02-02 — status:todo
  4. Governed AI use cases (customs extraction first; forecasting candidate) with owners, review rules, scale/stop gate — owner:business owners — by:2027-03-04 — status:todo
  5. Agent-readiness prep: automation inventory, risk appetite, kill-switch design — owner:COO + IT/governance — by:2027-03-04 — status:todo
quick_wins:
  - IT confirms 3 security items and fixes gaps — status:todo
  - Log spot checks and dispatcher overrides in one place — status:todo
  - Time the "margin per customer, last month" pull — status:todo
checks:
  - ETA accuracy, extraction error rate and customs hours visible on a dashboard
  - Margin per customer under an agreed definition, pulled quickly
  - Customs extraction has owner, measured effect and scale/stop decision
next_review: 2027-03-04
```

**Where to go next:** I can go deeper on any step. Options include a one-page checklist for the baseline sprint, a draft of your AI use-case register, an agent-readiness checklist, or a handoff summary for your team or IT. For a deeper free check, visit https://digitalage.sa/assessment

*من العصر الرقمي: digitalage.sa*
