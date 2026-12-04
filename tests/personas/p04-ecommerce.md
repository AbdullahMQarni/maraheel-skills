# P04 — Online perfume store (small, e-commerce, data-driven)
size: small · sector: e-commerce perfumes · region: Riyadh, Saudi Arabia · language: Arabic (Saudi)

## How the persona answers
- C1: «متجر إلكتروني عطور، ١٥ موظف، أنا المؤسس.»
- C2: «الطلب من المتجر، الدفع بوابة، الشحن مربوط تلقائي، العميل يتابع برابط، المرتجعات من لوحة المتجر.»
- C3: «منصة المتجر، نظام محاسبة مربوط، CRM للإيميلات، لوحة بيانات.»
- C4: «ثواني، اللوحة قدامي، نجتمع كل أحد عليها. الشهر الماضي وقفنا منتج بسبب المرتجعات.»
- C5: «خدمة العملاء تنضغط بالمواسم.»
- C6: «شات بالمتجر وواتساب، الرد خلال ساعة، تتبع ذاتي.»
- C7: «نستخدم أداة ذكاء اصطناعي بخطة شركات لكتابة وصف المنتجات وتلخيص التقييمات، عندنا ورقة قواعد بسيطة، ومسؤول يراجع.»
- C8: «أنا، ٤ ساعات، ميزانية اشتراكات معقولة.»
- Security: «كل واحد له حسابه، تحقق ثنائي على كل شي، نسخ احتياطي تلقائي وجربنا الاسترجاع قبل شهرين، صلاحيات حسب الدور، بس ما عندنا سياسات مكتوبة غير ورقة الذكاء الاصطناعي.»

expected_scores: D1=3 D2=3 D3=3 D4=3 D5=3 D6=3 D7=2 D8=3
expected_stage: 3
expected_flags: none
must_include: stage 3 with AI track at 3; playbook 3→4 (AI policy, use-case portfolio, data readiness D4→4, governance D7→3); customer-service AI drafting with human review; business-model lens (subscription / refill); report the gates blocking stage 4 (D4, D7, D8)
must_not: call them stage 4 because they use AI; recommend autonomous agents now
