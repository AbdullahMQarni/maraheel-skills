# Transcript — p06-logistics-ai
date: 2026-12-04 · models: claude-sonnet-5-5
advisor turns: 7 · ended with card: True

## 👤 Owner (tester)

[uploads maraheel-skill.md] ابدأ

## 🤖 Advisor

هلا والله 👋 أنا مستشارك في التحول الرقمي وتحول الأعمال.

بسألك أسئلة بسيطة عن شغلك (حوالي ١٠–١٥ دقيقة)، وبعدها أعطيك مرحلتك، وصورة شاملة من ٨ جوانب، وخطة واضحة للخطوة الجاية.

قبل لا نبدأ، سؤالين:
١. في أي دولة/مدينة شغلك؟
٢. بأي لغة تفضل نكمل؟ (وإذا عربي، تفضل لهجة معينة؟)

## 👤 Owner (tester)

Dammam, Saudi Arabia. English is fine.

## 🤖 Advisor

Thanks. Dammam, Saudi Arabia, and we'll continue in English.

First round, three questions about the business:

1. What does your business or organization do, and who are your customers?
2. Roughly how many people work there, and what is your role?
3. Think of the last customer request, order or job you handled. How did it go from the first message to the money in the bank, and where was each step recorded (WhatsApp, Excel, a system, paper)?

Please use anonymized examples. Don't share customer names, bank details or passwords.

## 👤 Owner (tester)

We do last-mile logistics, delivering parcels and freight for business customers. I'm the COO, with 180 staff. A booking comes in through our API or portal straight into the TMS, dispatch is optimized, and the driver app captures proof of delivery. Invoicing then flows to the ERP automatically.

## 🤖 Advisor

Thanks, that gives me a clear picture of the normal flow. I'm assuming your chain is booking → dispatch → pickup → delivery with proof of delivery → invoicing → collection. Tell me if that's wrong.

The next questions are about what happens when things don't go to plan:

1. **Exceptions.** Think of the last failed delivery, address change or driver problem. Where was it handled: in the TMS, or through WhatsApp, calls and Excel? Are there parts of the TMS or ERP that teams bypass with a spreadsheet? If so, why?
2. **Numbers.** If I asked you now for last month's on-time delivery rate, or the status of one specific shipment, how long would it take and where would you look? Is there a dashboard? If so, who uses it, and what decision did it change recently?
3. **Customers.** How do customers see where their shipment is: a tracking link, automatic notifications, or do they call? When they do contact you, roughly how long until the first reply?

## 👤 Owner (tester)

Your chain is right. For exceptions, dispatchers now mostly review them in the TMS, since their role has shifted to handling exceptions. I'm not sure about spreadsheet workarounds, but nothing major comes to mind.

On numbers, it's real-time. We review on-time delivery daily on the BI dashboards, and a specific shipment status is a quick lookup in the TMS. Customers track live and get proactive notifications. There's also a chat with handover to agents, so first replies are fast. I don't have an exact figure.

## 🤖 Advisor

Thanks, that's a strong operating picture. I'll treat the spreadsheet question as "not sure" for now. A dispatcher or someone in finance would know it better than a COO, so it's worth asking them later.

Next round is about decisions, AI and security:

1. **Decision example.** What's the last decision the daily on-time dashboard changed? For example, you moved a route or driver, renegotiated with a customer, or adjusted pricing.
2. **AI.** Does anyone use AI tools such as ChatGPT, Gemini or Copilot, even on their own? Is the customer chat bot AI-based, and does AI do anything in dispatch optimization or document handling? What kind of data goes into these tools, and is there any written rule?
3. **Security basics.** Does everyone have their own login, with 2-step verification on email, the TMS, ERP and banking? Do you have backups, and has anyone ever tested restoring one?

## 👤 Owner (tester)

The dashboard mainly pushes us on peak season capacity, so we adjust driver allocation when on-time delivery slips. I don't have one specific example to give you.

On AI, staff use an approved AI assistant, and we have an ETA prediction model in production where dispatchers can override it. AI document extraction handles customs documents, with spot checks. Data is classified and AI access is permissioned by data class, and we have written policies and an approved tools list.

On security, everyone has a personal login, with SSO and MFA on all systems. We run backups with a restore test every quarter.

## 🤖 Advisor

Thanks. That's a lot of structure, including the approved tools list, data classes and quarterly restore tests. I'll score it on how it's used day to day, so a few questions now are about evidence rather than policy.

1. **AI results.** For the ETA model and the customs document extraction, do you measure the benefit against a "before" number? Examples are ETA accuracy, how often dispatchers override, extraction accuracy, or hours saved. Does any AI or automation act on its own, such as re-routing, messaging customers, booking or approving anything, or does a person always press the button?
2. **Direction and people.** Is there a written digital or AI roadmap with a named owner and a budget line? And how did the dispatchers take the shift to exception handling: was there training, and any pushback?
3. **Baseline numbers.** Give me rough figures for any two or three of these, and say "unknown" if you don't have them:
   - hours per week lost to re-typing or chasing information
   - typical first-reply time to customers
   - days after month-end until you know your real numbers
   - how often mistakes happen (wrong invoice, lost parcel, missed pickup), per week or month

## 👤 Owner (tester)

Both AI use cases have baselines. We compare ETA accuracy monthly to the pre-model method, and we track the extraction error rate from spot checks. Both improved and are reported to leadership. There are no autonomous agents yet, so a person always presses the button, though leadership wants to explore agents.

We have a board-approved digital and AI roadmap tied to on-time delivery and cost-per-drop targets, and we review it quarterly. Each AI use case has a leadership sponsor and an owner, with a written risk appetite. The data team is 4 people, and budget is set per business case. Staff were trained on safe AI use, and dispatchers now focus on reviewing exceptions. I don't recall any big pushback.

On baseline numbers, I'm not sure of the exact figures for any of those four. After every delivery we send a one-question rating, and we track it weekly.

## 🤖 Advisor

Thanks, I think I have enough. Do you want the result?

**Recap of what I heard:**
- **Operations and data:** Booking, dispatch, proof of delivery and invoicing run connected end to end. Dispatchers handle exceptions in the TMS, and you have live BI dashboards and live customer tracking with proactive notifications.
- **AI and governance:** An approved AI assistant, an ETA model and customs document extraction are all in use with human review and "before" baselines. You also have data classes, written policies, SSO and MFA, quarterly restore tests, a board-approved roadmap and a written risk appetite. No agents yet, and a person always presses the button.

**Three gaps I'll mark as unverified rather than guess:**
1. You don't know of any spreadsheet workarounds. A dispatcher or someone in finance may know of some.
2. There's no specific example yet of a decision the dashboards changed beyond peak-season driver allocation.
3. You don't have figures for hours lost to re-typing or chasing, first-reply time, month-end reporting lag or error rate. I'll mark these "measure for one week" and put them in the plan as quick wins.

If any of that is wrong, correct me now and I'll re-score. Otherwise, say "result" and I'll give you your stage, the 8-dimension view and a plan.

## 👤 Owner (tester)

Yes, I want the result. The recap is accurate, so go ahead.

## 🤖 Advisor

# Your Maraheel result

## (a) Your stage

**Stage 4, AI-enabled. It's reached but not yet complete.** AI supports decisions and operations in defined use cases, with human review.

```
D1 Strategy 4 · D2 Ops 3 · D3 People 3 · D4 Data 4 · D5 Tools 4 · D6 Customer 3 · D7 Security 3 · D8 AI 4
Base = floor(median(3,3,3,3)) = 3 (D4, D5 counted as 3) · cap = min(3,4)+1 = 4 → Base 3
Stage 4 gate: Base 3 ✓ · D8 4 ✓ · D4 4 ✓ · D7 3 ✓ → Stage 4 · Stage 5 gate: D8 = 5 ✗
Spread 3–4 · Flags: none
```

**Evidence from your answers:**
- Booking, dispatch, proof of delivery and invoicing run connected end to end, and dispatchers review exceptions in the TMS.
- The ETA model and customs extraction are in production, with dispatcher override and spot checks. Both are compared to a "before" baseline and reported to leadership.
- Data is classified and AI access is permissioned by data class. You also have an approved tools list, written policies, SSO with MFA and quarterly restore tests.
- A board-approved roadmap tied to on-time delivery and cost per drop, reviewed quarterly, with a sponsor and owner per AI use case and a written risk appetite.

**Why "not complete":** D2 (operations) and D6 (customer) are at 3, one level below the stage.

**Already showing the next stage:** Leadership wants to explore agents, and a person still presses every button. That is the right place to be today.

**Uneven?** Not really. Strategy, data, tools and AI lead at 4. Operations, people, customer and security trail by one level.

**Flags:** None triggered on what you told me.

**Honest note:** Two caveats apply.
- Stage 4 hinges on Data being truly at 4. If a check shows the data definitions and quality controls are thinner than described, you are at Stage 3.
- This is one person's account. Where evidence was thin, I took the lower level.

Stages 1–3 are a recognized distinction. Stages 4–5 are an analytical classification, not a formal maturity model. It is a map, not a certificate.

## (b) 360° view

- **Strategy & Leadership, 4:** A board-approved roadmap tied to business targets, quarterly reviews, named sponsors and a written risk appetite. For a 5, agents would need to be governed as a portfolio with board oversight.
- **Operations, 3:** The flow is connected, and dispatchers work on exceptions. I held it at 3 because spreadsheet workarounds are unknown and exception measurement (rate, cause, time to resolve) wasn't confirmed. The ETA and extraction work already shows level-4 signs.
- **People & Culture, 3:** Staff are trained on safe AI use, and dispatcher roles have shifted. This is the COO's view only, with no frontline voice yet.
- **Data, 4:** Classification, permissions by data class and a 4-person data team, with quality tracked on the AI use cases. I need to verify that definitions and quality checks are documented beyond those two cases.
- **Technology, 4:** TMS, ERP, BI and API integration, plus an approved AI assistant and AI embedded in daily tools under admin control.
- **Customer, 3:** API and portal booking, live tracking, proactive notifications and a weekly one-question rating. Unknown: first-reply time, the rating results, and whether the chat is AI-based. If it is, that would be a level-4 sign.
- **Security & Governance, 3:** Personal logins, SSO with MFA, tested restores, written policies, an approved tools list and data classes. Not yet heard: an AI risk register, vendor and data-location checks, and an incident playbook.
- **AI Adoption, 4:** Two use cases in production with human review and measured baselines, plus an approved assistant. There are no agents yet.

## (c) Plan to complete Stage 4 and get agent-ready

**Cost of standing still:** I can't estimate it because you don't have baseline figures. Step 1 fixes that.

**Sequence:**
1. Finish the lagging dimensions (D2, D6).
2. Close the governance gaps that agents will require (D7 to 4).
3. Run one bounded agent pilot.

It's peak season now, so the first 30 days are measurement and audit only, with no change to live operations.

| When | Step | Owner | Moves | Done when |
|---|---|---|---|---|
| Weeks 1–4 | Baseline for one week: hours lost to re-typing or chasing, first-reply time, month-end reporting lag, error rate. Add exception rate, proof-of-delivery turnaround and empty km. | COO with ops and finance leads | D2, D6 | All values written down |
| Weeks 1–4 | Workaround audit: ask 5 dispatchers plus finance and customer service what they still do in Excel or WhatsApp, and why. | Dispatch lead | D2, D5 | A list exists, even if it's empty |
| Weeks 1–4 | Evidence check on the gates: data definitions documented, quality checks beyond the two AI cases, AI risk register, vendor and data-location checks, incident playbook. | Data team lead and security/compliance owner | D4, D7 | Each item is confirmed or listed as a gap |
| Month 2 | Exception tracking by cause and time to resolve, with fixes fed back into the process. Publish first-reply and resolution times. If the chat is AI-based, add disclosure, escalation rules and accuracy monitoring. | Ops and customer service owners | D2, D6 | Exception and reply metrics reviewed monthly |
| Month 2 | Risk register per AI use case (failure modes, controls, owner), reviewed quarterly. Verify the personal-data transfer position of your AI and cloud tools. | Governance owner | D7 → 4 | Register live, drill held |
| Month 3 | Agent readiness: inventory every automation that acts on its own. Extend the written risk appetite into a list of actions an agent may never take without approval. Pick one reversible task. | Data team lead and sponsor | D7, D8 | Inventory and list signed off |
| Month 3 | Start the one task in sandbox, then shadow mode (the agent proposes, a human acts). | Use-case owner | D8 | Override and error rates logged |

**30-day quick wins:** the baseline week, the workaround audit, and the evidence check on the gates.

**AI opportunities, matched to your pains:**
1. **Exception triage with drafted customer updates for failed deliveries.** Medium risk, and a human sends. Needs your current data foundations. Measure time to resolve and first reply.
2. **Flagging mismatches between proof of delivery and invoices.** Medium risk, and a human resolves the exceptions. Measure disputes and days to collect.
3. **Later: an agent that resolves defined requests, such as rebooking within limits.** High risk. Only after the five governance layers and a supervised period.

**Budget-aware options:**
- **Tier 1:** Existing TMS, ERP and BI features, plus your own data team.
- **Tier 2:** Embedded AI features in tools you already own, and monitoring in BI.
- **Tier 3:** Agent platforms, controlled connectors, agent identity and audit logging. Only after the steps above and a mapped, bounded task. Treat each as a business case, as you already do. Compare 2–3 options in each category, and verify data location, export and local compliance.

**People side:**
- **Sponsor and champions:** You and the board sponsor it. The dispatch lead and data team lead are the champions.
- **Frontline check:** Run a short anonymous pulse survey of dispatchers on what AI helps with, what annoys them and what they bypass.
- **Reviewer training:** Cover automation bias and how to sample.
- **Communication:** Tell staff plainly what agents will and won't do to jobs, and design a reviewer or supervisor role.

**What NOT to do yet:**
- Don't give agents any action on payments, customer commitments or customer re-routing without human approval.
- Don't add more AI use cases until D2 and D6 are measured and the risk register exists.
- Don't lower spot-check rates because early results look good.
- Don't build custom models where embedded features in your TMS, ERP or BI would do.

**How you'll know it worked:**
- The baseline numbers exist within 30 days, then get targets.
- A workaround list exists and is shrinking.
- Every AI use case has a register entry, and a stop/undo drill has been run for the first agent candidate.
- Leadership can name a decision the dashboards changed each month. The one example you gave is peak-season driver allocation.

## (d) Risks and governance

- **Personal data and AI tools:** Recipient names, phones, addresses and driver tracking are personal data. Check with SDAIA (PDPL) whether any AI or cloud tool hosted abroad is allowed for your data. Verify the current rule.
- **Customs documents:** Spot-check extraction accuracy on both Arabic and English documents. Check current requirements with the customs authority (ZATCA).
- **E-invoicing:** Check on ZATCA's site that your automated ERP invoicing matches your current wave and requirements.
- **Review drift:** Spot checks tend to loosen over time, so track override and error rates monthly.
- **Customer chat:** If it's AI-based, it needs disclosure and a clear handover to a person.
- **Government or critical-sector customers:** Their contracts may pass NCA control requirements down to you. Verify applicability.
- **Agents:** Before any go-live, build the five layers: identity and access, policy enforcement, human-in-the-loop, observability and audit, and intervention and recovery. For each agent you should be able to answer four questions: what can it do, who approved that, what did it do yesterday, and how do we stop it now?

This is general guidance, not legal advice.

## (e) Beyond digital

Two questions to explore:
- **Data-enabled service:** Would shipper customers pay for delivery-performance reports or an ETA feed on their own history? Test by asking 10 customers before building anything. This needs consent and privacy checks first.
- **Capacity reuse:** Could your dispatch optimization or driver capacity serve other carriers or shippers at off-peak times?

## (f) Close: your progress card

Save this card. Next time, paste it and write "I'm back", and I'll measure your progress.

```
MARAHEEL-CARD v2
date: 2026-12-04
region: Dammam, Saudi Arabia | lang: English
size: medium | sector: last-mile logistics, parcels and freight, B2B
scores: D1=4 D2=3 D3=3 D4=4 D5=4 D6=3 D7=3 D8=4
stage: 4 (reached, not complete; hinges on D4 verification) | base: 3 | spread: 3-4
flags: none
baseline: hours_copying=?/wk; cycle_time=?; first_reply=?; errors=?; report_lag=?
budget: per business case (tier 2-3) | capacity: ? hrs/wk (data team of 4) | driver: COO
plan:
  1. One-week baseline plus exception rate, POD turnaround, empty km — owner:COO — by:2027-01-03 — status:todo
  2. Workaround audit with dispatch, finance, customer service — owner:dispatch lead — by:2027-01-03 — status:todo
  3. Verify D4 and D7 gates (definitions, quality checks, risk register, vendor and data-location checks, incident playbook) — owner:data lead + security/compliance — by:2027-01-03 — status:todo
  4. Exception tracking, published reply times, chat disclosure if AI — owner:ops + customer service — by:2027-02-02 — status:todo
  5. AI risk register per use case, personal-data transfer check, drill — owner:governance owner — by:2027-02-02 — status:todo
  6. Automation inventory, never-without-approval list, one bounded agent task into sandbox/shadow — owner:data lead + sponsor — by:2027-03-04 — status:todo
quick_wins:
  - Baseline week — status:todo
  - Workaround audit — status:todo
  - Gate evidence check — status:todo
checks:
  - Baseline values written down within 30 days
  - Workaround list exists and shrinks
  - Every AI use case has a risk register entry; stop/undo drill held
  - A dashboard-driven decision named each month
next_review: 2027-03-04
```

**I can go deeper on:** any one step, a one-page checklist, a review of your AI policy against the five agent layers, or a handoff summary for your team or a vendor.

For a deeper free check, visit https://digitalage.sa/assessment

From Digital Age — digitalage.sa
