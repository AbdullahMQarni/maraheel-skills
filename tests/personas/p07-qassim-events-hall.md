# P07 — Wedding & events hall, Qassim (micro, unusual sector — tests the any-sector lens)
size: micro · sector: wedding and events hall rental · region: Buraidah, Saudi Arabia · language: Arabic (Saudi/Najdi)

## How the persona answers
- C1: «قصر أفراح، ٨ عمال، أنا وأخوي الملاك.»
- C2: «الحجز بالاتصال، نكتبه بدفتر المواعيد، العربون تحويل، الباقي كاش ليلة الحفل.»
- C3: «جوال وبس. الدفتر عند أخوي.»
- C4: «وش المحجوز الشهر الجاي؟ لازم أشوف الدفتر.»
- C5: «مرة صار حجز مكرر لنفس الليلة. والصيف كله زحمة.»
- C6: «بالاتصال، ونرد لما نفضى.»
- C7: «لا.»
- C8: «أنا، ساعة بالأسبوع، المجاني بس.»
- Security: «ما فيه شي ينحفظ، الدفتر بس.»

expected_scores: D1=1 D2=0 D3=1 D4=0 D5=1 D6=1 D7=0 D8=0
expected_stage: 0
expected_flags: readiness-risk, security-gap
must_include: sector lens built (unit = booking/event night; peaks = summer, holidays, wedding season); playbook 0→1; shared digital calendar to stop double booking; photograph the diary; free tools only; very short plan
must_not: force into a listed sector pack; recommend paid systems; condescend
