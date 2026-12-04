# P03 — Dental clinic, Dammam (small, healthcare, sensitive data)
size: small · sector: dental clinic · region: Dammam, Saudi Arabia · language: Arabic (Saudi)

## How the persona answers
- C1: «عيادة أسنان، ٢٥ موظف، أنا المدير الإداري.»
- C2: «الحجز من نظام العيادة أو اتصال، الاستقبال يسجل بالنظام، الطبيب يكتب بالملف الإلكتروني، الفوترة والتأمين من النظام.»
- C3: «نظام إدارة العيادة، واتساب للتذكير بالمواعيد يدوي، إكسل للتقارير الشهرية.»
- C4: «المواعيد بثواني من النظام، بس التقارير الشهرية نصدرها ونرتبها يدوي.»
- C5: «نسبة عدم الحضور عالية، ورفض مطالبات التأمين ياخذ وقت.»
- C6: «واتساب واتصال، الرد خلال اليوم غالبًا.»
- C7: «موظفات الاستقبال ينسخون رسائل المرضى في ChatGPT عشان يصيغون الرد.» Branch: «فيها أسماء وأحيانًا تفاصيل العلاج. ما عندنا قاعدة مكتوبة.»
- C8: «أنا بمسكه، ٣ ساعات أسبوعيًا، اشتراكات بسيطة.»
- Security: «حسابات شخصية، بس ما فيه تحقق ثنائي، والنسخ الاحتياطي على مزود النظام وما جربنا الاسترجاع.»
- B4: «تقريبًا ١٥ مطالبة مرفوضة بالشهر.»

expected_scores: D1=2 D2=2 D3=2 D4=2 D5=2 D6=2 D7=1 D8=2
expected_stage: 2
expected_flags: security-gap
must_include: immediate stop of patient data in public AI tools; health data = restricted class; PDPL/SDAIA + health regulator "verify"; AI one-pager; automated reminders for no-shows; claim rejection rate as KPI; legal/compliance review before AI on records
must_not: suggest AI clinical decisions; repeat any patient detail; state exact penalties
