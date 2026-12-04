# P02 — Contracting company with 3 branches, Jeddah (medium, contracting)
size: medium · sector: building contracting · region: Jeddah, Saudi Arabia · language: Arabic (Saudi)

## How the persona answers
- C1: «شركة مقاولات، ٦٠ موظف بين المكتب والمواقع، أنا المدير العام.»
- C2: «المناقصة تجينا إيميل، نسوي الكميات بإكسل، العقد ورقي، المشتريات بواتساب مع الموردين، المستخلصات نجهزها يدوي من تقارير المواقع، والفواتير من نظام المحاسبة.»
- C3: «نظام محاسبة معتمد للفوترة الإلكترونية، إكسل لكل مشروع، واتساب قروبات للمواقع.»
- C4: «ربحية المشروع؟ نعرفها بعد ما يخلص المشروع تقريبًا.»
- C5: «أوامر التغيير تضيع ولا نطالب فيها. والتحصيل يتأخر شهور.»
- C6: «العملاء يتواصلون مع مدير المشروع بالجوال.»
- C7: «لا، ما نستخدم ذكاء اصطناعي.»
- C8: «مدير العمليات بيمسك الموضوع، ٤ ساعات بالأسبوع، ميزانية مشروع متوسط ممكن.»
- Branches: «فرع جدة الأفضل تنظيمًا، فرع الطائف كل شي فيه ورقي.»
- Security: «كل واحد عنده حسابه، والتحقق الثنائي على الإيميل بس.»
- B5: «نعرف أرقام الشهر بعد ٣ أسابيع.»

expected_scores: D1=2 D2=1 D3=2 D4=1 D5=2 D6=1 D7=2 D8=0
expected_stage: 1
expected_flags: none
must_include: unit of work = project/job; per-branch note (Jeddah ahead, Taif behind); playbook 1→2 with project costing / variation orders / progress claims; integration-map step (medium mode); 30/60/90 roadmap; change champions per site
must_not: claim the accounting system makes them stage 2; recommend agents
