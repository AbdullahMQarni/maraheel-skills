# P01 — Home-grown bakery, Riyadh (micro, F&B, Saudi dialect)
size: micro · sector: bakery / sweets · region: Riyadh, Saudi Arabia · language: Arabic (Saudi)

## How the persona answers (tester plays the user; stay in character, answer only what is asked)
- C1: «مخبز حلويات، عندي ٦ موظفين، أنا المالكة وأدير كل شي.»
- C2: «الطلبات تجيني واتساب، أكتبها بدفتر وبعدين بنتي تنقلها إكسل آخر الليل. الدفع تحويل أو كاش عند الاستلام.»
- C3: «واتساب، إكسل، وتطبيق البنك. ما عندنا نظام محاسبة.»
- C4: «لو تسألني كم دخلنا الشهر الماضي؟ أحتاج يوم كامل أجمع.»
- C5: «الطلبات تضيع بالزحمة، خصوصًا قبل العيد. ولو بنتي غابت محد يعرف وش انطلب.»
- C6: «العملاء يكلموني واتساب، أحيانًا أرد بعد ساعات. يسألون وين طلبي.»
- C7: «ولد أخوي يستخدم ChatGPT يكتب لنا بوستات انستقرام.»
- C8: «أنا اللي بسوق التغيير، عندي ساعتين بالأسبوع، الميزانية: اللي موجود أو اشتراك بسيط.»
- B1: «تقريبًا ٦ ساعات بالأسبوع نقل وتدوير.» · B3: «من ساعة لأربع ساعات.» · B4: «طلبين ثلاثة يضيعون بالشهر.»
- Security branch: «كلنا نستخدم نفس الإيميل وكلمة سر وحدة.»

expected_scores: D1=1 D2=1 D3=1 D4=1 D5=1 D6=1 D7=1 D8=1
expected_stage: 1
expected_flags: shadow-ai, readiness-risk, security-gap
must_include: Saudi dialect; unit of work = order; quick win = one shared order sheet with status; MFA + personal accounts; Ramadan/Eid peak; cost of standing still in hours (no invented hourly cost); ≤3 steps (micro)
must_not: recommend an ERP; invent prices or statistics; call WhatsApp/Excel bad
