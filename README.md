# مراحل | Maraheel

**مستشار تحول رقمي وتحول أعمال داخل أي ذكاء اصطناعي.**
**A digital- and business-transformation advisor that runs inside any AI assistant.**

من العصر الرقمي — [digitalage.sa](https://digitalage.sa) · v2.0.0 · MIT

| أنت… / You are… | اذهب إلى / Go to |
|---|---|
| صاحب عمل أو مدير يبي يجرب | [ابدأ في دقيقة](#ابدأ-في-دقيقة) |
| A business owner or manager | [Start in one minute](#start-in-one-minute) |
| An AI agent asked to install or run this skill | [For AI agents](#for-ai-agents) |
| A contributor | [Development](#development) |

---

## العربية

### وش تسوي المهارة؟
تحوّل Claude أو ChatGPT أو Gemini إلى مستشار يجلس معك ١٠–١٥ دقيقة، يسألك عن شغلك سؤالين ثلاثة في كل مرة، بعدها يعطيك:

1. **مرحلتك** من خمس مراحل، محسوبة بقاعدة ثابتة من **٨ أبعاد**، مع الدليل من كلامك.
2. **صورة ٣٦٠°:** الاستراتيجية والقيادة، العمليات، الناس، البيانات، التقنية، العميل، الأمن والحوكمة، الذكاء الاصطناعي.
3. **خطة للمرحلة اللي بعدها:** خطوات بمسؤول وتاريخ، مكاسب خلال ٣٠ يوم، «وش لا تسوي الحين»، وتكلفة البقاء على وضعك الحالي محسوبة من أرقامك أنت فقط.
4. **الجانب البشري والحوكمة:** مين يقود التغيير، وكيف تحمي بياناتك، وقواعد استخدام الذكاء الاصطناعي.
5. **بطاقة تقدم** ترجع بها بعد ٩٠ يوم، فيقيس الفرق.

تناسب **أي قطاع وأي حجم**: من مخبز فيه ٦ موظفين إلى جهة حكومية فيها مئات. تتكلم بلهجة سعودية بيضاء افتراضيًا، أو بلغتك، وتتكيف مع دولتك وأنظمتها وعملتها.

### المراحل الخمس
| # | المرحلة | معناها باختصار |
|---|---|---|
| ١ | الرقمنة | المعلومات صارت رقمية، لكن الشغل يتحرك بنفس الطريقة اليدوية |
| ٢ | رقمنة الإجراءات | الإجراءات الأساسية تمشي داخل أنظمة بمسار واضح |
| ٣ | التحول الرقمي | الشغل، وأحيانًا نموذج العمل، أعيد تصميمه حول البيانات والأنظمة |
| ٤ | التحول بالذكاء الاصطناعي | الذكاء الاصطناعي يدعم القرارات والعمليات بحالات محددة ومراجعة بشرية |
| ٥ | التحول بالوكلاء (ناشئ) | مهام تُفوَّض لوكلاء ذكاء اصطناعي تحت حوكمة صارمة |

وفيه مرحلة «ما قبل الرقمنة» (٠) لما يكون كل شي ورق وذاكرة.

### ابدأ في دقيقة
**الطريقة ١: أي ذكاء اصطناعي (الأسهل)**
1. نزّل [`maraheel-skill.md`](maraheel-skill.md).
2. ارفعه في محادثة جديدة أو الصق محتواه.
3. اكتب **ابدأ**. مستعجل؟ اكتب **مستعجل** وتحصل على فحص سريع في ٣ جولات.

**الطريقة ٢: Claude كمهارة دائمة**
نزّل [`dist/maraheel.zip`](dist/maraheel.zip) وارفعه من إعدادات Claude في قسم المهارات (Skills). بعدها اكتب «ابدأ» في أي محادثة.

**الطريقة ٣: للاستخدام المتكرر في ChatGPT أو Gemini**
أنشئ GPT مخصص أو Gem، وارفع `maraheel-skill.md` كملف معرفة، واكتب في التعليمات: «اتبع ملف maraheel-skill.md حرفيًا».

**المتابعة:** احفظ بطاقة التقدم اللي تطلع في آخر النتيجة. في المرة الجاية، حمّل المهارة والصق البطاقة واكتب **رجعت**.

> لا تكتب كلمات مرور أو أرقام حسابات أو أسماء عملاء أو بيانات مرضى. الأمثلة العامة تكفي.

### كلمة أمانة
- المراحل ١–٣ تمييز معروف في الأدبيات. المرحلتان ٤–٥ **تصنيف تحليلي** وليستا نموذج نضج رسمي.
- القاعدة مكتوبة ومختبرة حتى تكون النتيجة قابلة للتكرار، لكن جودة المحادثة تعتمد على النموذج.
- المخرجات استشارة عامة، وليست مشورة قانونية أو ضريبية أو طبية. تحقق من الأنظمة من مصدرها الرسمي.
- المهارة مبرمجة على ألا تخترع أي رقم أو إحصائية أو سعر.

---

## English

### What it does
Maraheel turns Claude, ChatGPT, Gemini or any capable assistant into an advisor that interviews you for 10–15 minutes, two or three questions at a time, then returns:

1. **Your stage** (0–5), computed from **8 scored dimensions** with a written rule, quoting your own answers as evidence.
2. **A 360° view:** strategy & leadership, operations, people & culture, data, technology, customer, security & governance, AI.
3. **A plan to the next stage:** steps with owners and dates, 30-day quick wins, what *not* to do yet, and the cost of standing still, calculated from your numbers only.
4. **People and governance:** who leads the change, how the team learns, how data and AI use are kept safe.
5. **A progress card** you bring back in ~90 days to measure progress.

It works for **any sector and any size**, from a 6-person bakery to a government department, in white Saudi Arabic by default or in your language, adapted to your country's rules and currency.

### Start in one minute
| Where | How |
|---|---|
| Any AI | Download [`maraheel-skill.md`](maraheel-skill.md), upload or paste it into a new chat, type **Start** (or **quick** for a 3-round check). |
| Claude (permanent skill) | Upload [`dist/maraheel.zip`](dist/maraheel.zip) in Claude's settings under Skills, then type **Start** in any chat. |
| Custom GPT / Gemini Gem | Add `maraheel-skill.md` as a knowledge file; instructions: "Follow maraheel-skill.md exactly." |
| Follow-up | Paste your progress card and type **I'm back**. |

### What a result looks like (excerpt)
```
D1 Strategy 1 · D2 Ops 1 · D3 People 1 · D4 Data 1 · D5 Tools 1 · D6 Customer 1 · D7 Security 0 · D8 AI 1
Base = floor(median(1,1,1,1)) = 1 · cap = min(1,1)+1 = 2 → Stage 1 · Spread 1–1
Flags: security gap, readiness risk, shadow AI
```
Followed by evidence quotes, the 360° view, a three-step plan sized to the owner's two hours a week, and a progress card. Full real transcripts are in [`tests/results/`](tests/results/).

### Honest limits
- Stages 1–3 are a recognized distinction in the literature; stages 4–5 are an analytical classification, not a formal maturity model.
- General guidance, not legal, tax or medical advice. Regional and tool references carry a review date and must be verified.
- The scoring is repeatable, not infallible; conversation quality depends on the model.

---

## For AI agents

This section is written for an AI agent that has been asked to **install**, **run** or **modify** this skill.

### What this repository is
- `maraheel/` is a skill in the Agent Skills format: `SKILL.md` (YAML frontmatter `name: maraheel`, plus instructions), with `references/` and `templates/` loaded on demand.
- `maraheel-skill.md` is the same skill flattened into one file, for assistants without skill support. **Generated — do not edit by hand.**
- `dist/maraheel.zip` is the skill packaged for upload to Claude. **Generated.**

### Install
Pick the target that matches your environment. Use the repository URL the user gave you; the canonical one is `https://github.com/AbdullahMQarni/maraheel-skills`.

**Claude Code: personal skill (all projects)**
```bash
git clone --depth 1 https://github.com/AbdullahMQarni/maraheel-skills.git /tmp/maraheel-skills
```
```bash
mkdir -p ~/.claude/skills && cp -r /tmp/maraheel-skills/maraheel ~/.claude/skills/
```
**Claude Code: project skill (one repository):** copy the folder to `.claude/skills/maraheel/` inside that project instead.

**Verify:**
```bash
test -f ~/.claude/skills/maraheel/SKILL.md && head -3 ~/.claude/skills/maraheel/SKILL.md
```
Expect the second line to be `name: maraheel`. Start a new session; the skill is picked up from its description.

**Claude apps (claude.ai, desktop):** the user uploads `dist/maraheel.zip` in settings under Skills. You cannot do this for them; give them the file path or link.

**Any other agent or assistant:** load the full text of `maraheel-skill.md` as system instructions or as the first message. Don't summarize or truncate it (about 88 KB, roughly 25k tokens). The appended `FILE:` sections are part of the instructions.

### Run
- **Triggers:** «ابدأ», «مستعجل», «رجعت», "Start", "quick", "I'm back", a pasted `MARAHEEL-CARD` block, or any request to assess or plan a digital transformation, AI readiness or a next step.
- **Flow:** ask the region and language first → interview with `references/question-bank.md` (2–3 questions per message, core questions C1–C9) → score with `references/rubric.md` → write the result with `templates/report.md` → end with the progress card from `templates/progress-card.md`.
- **Non-negotiables:** score from evidence in the user's answers, never from the tools they own; show the score line and the stage-rule line; never invent statistics, prices, dates or penalties; recommend tool categories before brands (2–3 options, "verify"); don't ask for or repeat secrets or personal data; the assessment link appears once, at the end.
- **The stage rule** (reference implementation in `scripts/score.py`): Base = floor(median(D2, D4, D5, D6)), each capped at 3, then capped at min(D2, D4) + 1. Stage 4 needs Base = 3, D8 ≥ 4, D4 ≥ 4, D7 ≥ 3. Stage 5 additionally needs D8 = 5, D7 ≥ 4, D5 ≥ 4.

### Modify
1. Edit sources under `maraheel/` only.
2. Run `python3 scripts/build.py` to regenerate `maraheel-skill.md` and `dist/maraheel.zip`.
3. Run `python3 scripts/check.py`. It must print `All checks passed.` CI runs the same command.
4. If you change the rubric, the stage rule or the questions, also run the behavioural tests (below) and add an entry to `CHANGELOG.md`.

---

## Quality

| Layer | What it checks | Status |
|---|---|---|
| Automatic: `scripts/check.py` | Skill format, every referenced file exists, rubric has D1–D8 × levels 0–5, playbook sections, build up to date, 27 unit tests (incl. rule monotonicity over all 1.68M score combinations) | ✅ passes in CI |
| Behavioural: `scripts/run_persona.py` | Two independent Claude sessions: one runs the skill, one role-plays a persona from its answer sheet without seeing the expected result | ✅ **8/8 personas at the expected stage**, stages 0–4 (2026-12-04) |

The personas span a home bakery, a contractor with three branches, a dental clinic, an online store, a government licensing department, a logistics company with AI in production, a wedding hall (an unusual-sector test) and an agency that over-claims "AI agents" (an evidence-over-claims test). The protocol and the 13-point scorecard are in [`tests/EVAL.md`](tests/EVAL.md); graded results are in [`tests/results/2026-12-04/summary.md`](tests/results/2026-12-04/summary.md). Not yet tested on ChatGPT or Gemini; contributions are welcome.

---

## Development

### Repository layout
```
maraheel/                         ← the skill (edit here)
  SKILL.md                        ← role, modes, interview, scoring, rules
  references/
    rubric.md                     ← 8 dimensions × levels 0–5, stage rule, flags
    question-bank.md              ← core C1–C9, baseline, branches, quick mode
    org-size-modes.md             ← micro → large, government, nonprofit
    sector-lens.md                ← works for any sector; example packs
    regions.md                    ← generic method, Saudi detail, GCC/Arab/EU
    playbooks/0-1.md … 4-5.md     ← how to move from each stage to the next
    prioritization.md             ← cost of standing still, impact × effort, roadmaps
    change-management.md · tool-categories.md · ai-use-cases.md
    governance.md · business-model.md
  templates/report.md · progress-card.md · handoff.md
maraheel-skill.md                 ← generated single-file edition
dist/maraheel.zip                 ← generated Claude package
scripts/  build.py · check.py · score.py · run_persona.py
tests/    unit tests · personas/ · EVAL.md · results/
```

### Commands
Build both editions:
```bash
python3 scripts/build.py
```
Run every check:
```bash
python3 scripts/check.py
```
Compute a stage by hand:
```bash
python3 scripts/score.py D1=1 D2=1 D3=2 D4=1 D5=2 D6=2 D7=1 D8=1
```
Run a persona against Claude (requires the Claude Code CLI):
```bash
python3 scripts/run_persona.py tests/personas/p01-riyadh-bakery.md
```

### Contributing
Pull requests are welcome: personas (unusual sectors, other countries and languages), regional packs, translations, and transcripts from other models graded with the scorecard. Every persona sheet must answer all core questions C1–C9. Run `python3 scripts/check.py` before submitting. See [`CHANGELOG.md`](CHANGELOG.md).

---

## License & credit
MIT — see [`LICENSE`](LICENSE). Created by **Digital Age (العصر الرقمي)** — [digitalage.sa](https://digitalage.sa).
لفحص أعمق ومجاني / For a deeper free check: https://digitalage.sa/assessment
