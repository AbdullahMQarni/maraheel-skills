# Transcript — p08-dubai-agency-hype
date: 2026-12-04 · models: claude-sonnet-5-5
advisor turns: 7 · ended with card: True

## 👤 Owner (tester)

[uploads maraheel-skill.md] ابدأ

## 🤖 Advisor

هلا والله 👋 أنا مستشارك في التحول الرقمي وتحول الأعمال. بسألك أسئلة بسيطة عن شغلك (حوالي ١٠–١٥ دقيقة)، وبعدها أعطيك مرحلتك، وصورة شاملة، وخطة واضحة للخطوة الجاية.

قبل لا نبدأ، سؤالين بس:
١. في أي دولة/مدينة شغلك؟
٢. بأي لغة تفضل نكمل؟ (وإذا عربي، تبي لهجة بيضاء سعودية أو لهجة ثانية؟)

## 👤 Owner (tester)

Dubai, UAE. English is fine.

## 🤖 Advisor

Thanks, Dubai and English it is. I'll keep it practical and short.

Let's start with the basics:

1. What does the business do, and who are your customers?
2. Roughly how many people work there, and what's your role?
3. Think about the **last** customer request or order you handled. How did it come in, and where was it recorded at each step, from the first message through to the money arriving in the bank?

One note: please use anonymized examples (no customer names, bank details or passwords).

## 👤 Owner (tester)

We're a digital marketing agency, 12 people, I'm the founder. We're basically an AI-first agency, we run AI agents. Our clients are businesses who need social media and content.

Last request came in by WhatsApp, we put it in our task tool, approvals go back and forth on WhatsApp, and then the invoice goes out from the accounting tool.

## 🤖 Advisor

Thanks, that's a clear picture. Your flow is WhatsApp in, task tool, WhatsApp approvals, then accounting tool. The AI-first part is the most interesting bit, and I'd like to see how it works in practice rather than in theory.

1. Tell me about the **last time an AI agent did a piece of client work**. What did it do, and what could it access (client accounts, social platforms, files)? Who checked the output before it went out?
2. If I asked you right now, "what's the status of client X's content this week?" and "how much did we invoice last month?", where would you look and how long would it take?
3. Which tools does the team use **every day**, and does everyone use the task tool? Or do some jobs only live in WhatsApp threads?

## 👤 Owner (tester)

Last one was our automation posting content to a client's social accounts, it uses my login. Honestly nobody really checks it before it goes out, if it posts something wrong we just delete it.

For client status I'd check the task tool and then ask the account manager, each has their own sheet for results. Invoicing I'd pull from the accounting tool, that's quick.

Daily we use the task tool, Google Workspace, accounting, a few AI tools and the automation tool. Not everyone sticks to the task tool though, a lot of stuff lives in the WhatsApp groups with each client.

## 🤖 Advisor

Got it. The automation posts to client accounts under your login with no review step, and that will be a main point in your result. Let's fill in a few more gaps first.

1. **AI and data:** What kind of client data goes into the AI tools (briefs, brand files, ad account details, performance reports)? Do you have any written rules, and do you approve which tools the team uses?
2. **Security basics:** Does each person have their own login, with 2-step verification on email, bank and social accounts? Are there backups, and has anyone ever restored one?
3. **Capacity:** Who would drive improvements, how many hours a week could they give, and what budget range is realistic (existing tools only, small monthly spend, a one-off project, or rather not say)?

## 👤 Owner (tester)

Client data all goes into the tools, briefs, brand files, reports, whatever's needed. No written rules, everyone uses whatever AI they like.

MFA is on some accounts only, and we share logins for the client accounts. Not sure about backups, nobody's ever restored anything.

That'd be me, about 3 hours a week. Budget is small subscriptions only.

## 🤖 Advisor

Thanks for being straight about that. It helps me give you an honest picture. I need a few numbers from you to use as your baseline, so we can later check whether things improved. Rough guesses are fine, and "don't know" is a valid answer.

1. Roughly how many **hours a week** across the team go into chasing approvals, copying information between WhatsApp, the task tool and the sheets, or compiling client reports?
2. How long does a client usually wait for a **first reply** to a WhatsApp message? And how many days after month-end do you know your real numbers?
3. How often do **mistakes** happen (wrong post, missed deadline, approval lost in a chat, wrong invoice)? Per week or per month is fine.

## 👤 Owner (tester)

Honestly I'm not sure on the hours, but client reporting alone takes days every month, and the chasing and copying on top of that is a lot. Replies are usually same day, but I don't track it. Real numbers take about a week after month-end.

Mistakes happen maybe a couple of times a month, mostly a wrong post or an approval lost in WhatsApp. We don't log them, so that's a guess.

## 🤖 Advisor

I think I have enough. Want the result?

**Quick recap, so you can correct me:**
- You're a 12-person digital marketing agency. Work flows from WhatsApp to a task tool, with approvals back on WhatsApp, then invoicing from an accounting tool. Status often lives in WhatsApp groups and account managers' own sheets.
- Automations post to client accounts under your login with no review. Client data goes into whatever AI tools people choose, with no written rules. MFA is only partial, client logins are shared, and backups have never been tested.
- Client reporting takes days each month, real numbers take about a week after month-end, and there are a couple of errors a month. You have about 3 hours a week and a budget of small subscriptions only.

Anything wrong or missing? If not, say "yes" and I'll give you your stage, the 360° view, and the plan.

## 👤 Owner (tester)

Yes, that's accurate. Go ahead with the result.

## 🤖 Advisor

# Your Maraheel result

## (a) Your stage

**Stage 1: Digitization.** Your information is digital, but work still moves by hand: WhatsApp to task tool, WhatsApp for approvals, separate sheets for results. This is a place to start, not a verdict.

```
D1 Strategy 1 · D2 Ops 1 · D3 People 1 · D4 Data 1 · D5 Tools 2 · D6 Customer 1 · D7 Security 1 · D8 AI 1
Base = floor(median(1,1,1,2)) = 1 · cap = min(1,1)+1 = 2 → Stage 1 · Spread 1–2 (not uneven)
```

**Evidence, in your words:**
- "Not everyone sticks to the task tool… a lot lives in the WhatsApp groups." The work isn't fully in the system yet.
- "Each account manager has their own sheet for results." There's no single source of truth for client results.
- "Nobody really checks it before it goes out." There's no review step on automated posting.
- "Client reporting takes days every month" and "real numbers take about a week after month-end." That's a lot of manual assembly.

**Already showing stage 2:** You use purpose tools daily (task tool, accounting, Workspace, automation tool), and invoicing from the accounting tool is quick. That's why Tools (D5) is at 2.

**An honest note on "AI-first":** You're AI-first in what you use, but the rubric scores evidence of how AI is governed and used. You have no written rules, no approved tools and no review. So AI (D8) scores 1 for now, not higher. The posting automation acts on its own, but with none of the controls that would make it a stage 4–5 capability. That's fixable quickly, and it's your biggest lever.

**Flags:**
- **Readiness risk:** Strategy (D1) and People (D3) are both at 1. No written goals or named owners yet, so people and ownership come before new tools.
- **Security gap:** Shared client logins, partial MFA and untested backups.
- **Shadow AI:** Everyone uses whatever AI they like, with client data, and no one approves the tools.

*Stages 1–3 are a recognized distinction (digitization, digitalization, digital transformation). Stages 4–5 are an analytical classification, not a formal maturity model. This is a map, not a certificate.*

## (b) 360° view

- **Strategy & Leadership: 1.** You're clearly committed, but there are no written priorities, budget line or named owner beyond you.
- **Operations: 1.** The task tool exists, but approvals and many requests live in WhatsApp. Reporting is assembled by hand.
- **People & Culture: 1.** Tool use is individual and self-taught. No one owns systems or the "how we work" rules.
- **Data: 1.** Results sit in per-person sheets, approvals sit in chat threads, and backups are unknown.
- **Technology: 2.** Good daily-use tools, but they aren't connected, and the task tool isn't the single home for work.
- **Customer: 1.** Same-day replies (untracked). Clients learn status by asking, and there's no self-service view.
- **Security & Governance: 1, leaning toward 0 for client accounts.** Shared logins, partial MFA, no tested restore.
- **AI: 1 on the rubric.** It's used widely with client data, there are no rules, and the automation acts with no review.

## (c) Plan to the next stage (Stage 1 to 2)

**Cost of standing still:** I won't put a number on it. You don't know the weekly hours or an hourly cost, and I won't invent them. What we know: reporting takes days every month, month-end numbers arrive about a week late, and roughly two errors a month reach clients. Measuring this for one week is a quick win below.

**Steps, in order** (sized to your ~3 hrs/week and small-subscription budget):

| When | Step | Owner | Moves |
|---|---|---|---|
| Weeks 1–4 | **1. Lock down access and the posting automation** (see quick wins) | You | D7, D8 |
| Weeks 3–6 | **2. Name a champion** (an account manager or ops lead) and agree one rule: *work and approvals live in the task tool; WhatsApp is for conversation only* | You + champion | D1, D3, D2 |
| Months 2–3 | **3. Map your top process on one page** (request → draft → approval → publish → invoice → report). Mark every copy and chase point. Define statuses (e.g. briefed → in progress → awaiting client approval → approved → published). | Champion | D2 |
| Months 2–3 | **4. Move approvals into the tool.** Test first whether your task tool can do client approvals (guest access, approval status, comments). If not, try a simple form or approval step before buying anything. | Champion | D2, D6 |
| Month 3 | **5. One shared results template** to replace the per-person sheets, with one place and one structure. Stage 2 to 3 work such as dashboards can wait until this is stable. | Account managers | D4 |

**30-day quick wins (2–3 hrs/week):**
1. **Take the automation off your personal login.** Use each platform's delegated or business-level access, with a dedicated automation identity and the minimum permissions. Add a review gate so automated posts are queued as drafts and a human approves before publishing. Check each platform's terms on agency access and shared logins.
2. **MFA everywhere that matters** (email, bank, accounting, social admin). Put client credentials in a password manager's shared vault instead of shared logins passed around in chats. Confirm what is actually backed up, and restore one file as a test.
3. **Measure one week of baseline.** Log hours on reporting and chasing, first-reply times, and every error.

**Budget options:**
- **Tier 1 (free/existing):** Workspace and task-tool features, built-in MFA, platform-native delegated access, Google Forms, Looker Studio.
- **Tier 2 (small subscriptions):** a password manager (e.g. Bitwarden, 1Password), a social scheduling/approval tool category (compare 2–3, such as Buffer, Hootsuite or Sprout Social), and a business AI plan with admin controls and clear data terms (e.g. ChatGPT Business, Claude Team, Gemini in Workspace). *Verify current features, prices, data terms and data location before choosing.*
- **Tier 3:** not needed yet.

**People side:** You lead by using the task tool yourself, even for approvals you'd normally send on WhatsApp. The champion sits with each account manager in week one. Tell the team the reason in their terms: fewer lost approvals, less report assembly, no more "who has the latest version?" Then retire the old per-person sheets so there's only one way.

**What NOT to do yet:**
- Don't add more agents or give existing ones more autonomy until the review gate and access fix are in.
- Don't buy a new all-in-one agency platform before you've mapped your process.
- Don't build cross-system dashboards on top of scattered data.
- Don't put more client data into unapproved AI tools.

**How you'll know it worked** (checked against your baseline):
- Every client approval is traceable in the task tool, and no automated post goes out without an approval record.
- Month-end numbers in about 3 working days, from about a week today.
- Client reporting time falls from "days" to a figure you measure in week one, and logged errors fall from ~2 a month.
- 100% MFA on key accounts, no shared client logins, and one successful restore test.

## (d) Risks and governance

**Right now, for your posting automation:**
- What can it do? Anything your login can do.
- Who approved that? Nobody.
- What did it do yesterday? Unknown.
- How do we stop it? Delete the post, after the fact.

If any answer is unclear, it isn't ready for autonomy. The quick wins above fix this at the basic level. The full five-layer agent governance (identity, policy enforcement, human approval, audit logs, kill-switch) is stage 4–5 work. For now, aim for a separate identity, limited permissions, an approval gate and a simple log.

**Data handling:** Start with four classes. Public (published content) can go in any tool. Internal (your procedures) goes in approved tools. Confidential (briefs, brand files, performance reports) goes in approved business-plan tools only, using the minimum needed. Restricted (ad-account credentials, client financials, personal data about people) stays out of AI tools unless reviewed.

**Local rules (verify the current position):** Check the UAE's federal personal-data-protection law and its regulator, especially on sending client or personal data to tools hosted abroad. If you're in a free zone, the DIFC or ADGM regimes may differ. Also check your client contracts for confidentiality clauses on AI use.

**Next:** I can draft your one-page AI acceptable-use rule and approved-tools list.

## (e) Beyond digital (one idea, for later)

You work AI-first, so you may be able to turn your delivery into something clients can see. For example, a retainer with a live status and results view for each client. Would your clients pay for that, or stay longer because of it? A cheap test is to ask 5–10 clients before building anything. It needs stage 2 foundations first: approvals in the tool and one clean results template.

## (f) Close

**Save this card.** Next time, paste it and write "I'm back", and I'll measure your progress.

```
MARAHEEL-CARD v2
date: 2026-12-04
region: Dubai, UAE | lang: English
size: small | sector: digital marketing agency (social media & content, AI-assisted delivery)
scores: D1=1 D2=1 D3=1 D4=1 D5=2 D6=1 D7=1 D8=1
stage: 1 | base: 1 | spread: 1-2
flags: readiness risk, security gap, shadow AI
baseline: hours_copying=?/wk (measure); cycle_time=?; first_reply=same day (untracked); errors=~2/month (guess); report_lag=~1 week; client_reporting=days/month
budget: tier 2 | capacity: 3 hrs/wk | driver: founder
plan:
  1. Lock down access + approval gate on automated posting — owner:founder — by:2027-01-03 — status:todo
  2. Name champion; task tool is the single home for work and approvals — owner:founder — by:2027-01-15 — status:todo
  3. Map top process on one page, define statuses — owner:champion — by:2027-02-15 — status:todo
  4. Move client approvals into the task tool — owner:champion — by:2027-03-01 — status:todo
  5. One shared results template — owner:account managers — by:2027-03-04 — status:todo
quick_wins:
  - Automation off personal login, drafts-then-approve gate — status:todo
  - MFA on key accounts + password manager, no shared client logins, one restore test — status:todo
  - One week of baseline measurement (hours, replies, errors) — status:todo
checks:
  - Every approval traceable in the task tool; no unapproved automated posts
  - Month-end numbers in ~3 working days
  - Reporting time and logged errors down from baseline
next_review: 2027-03-04
```

**Want to go deeper?** I can write the one-page AI-use rule, build a one-page checklist for the access and approval-gate fix, or sketch the process map with you. I can also prepare a handoff summary if you want to share this with your team.

For a deeper free check, visit https://digitalage.sa/assessment

*From Digital Age: digitalage.sa*
