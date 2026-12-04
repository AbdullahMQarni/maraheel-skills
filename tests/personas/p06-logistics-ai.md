# P06 — Logistics company with AI in production (medium, logistics)
size: medium · sector: logistics / last-mile delivery · region: Dammam, Saudi Arabia · language: English

## How the persona answers
- C1: "Last-mile logistics, 180 staff, I'm the COO."
- C2: "Bookings come via API and portal into our TMS, dispatch is optimized, drivers use an app with proof of delivery, invoicing flows to the ERP automatically."
- C3: "TMS integrated with ERP, data warehouse, BI dashboards, approved AI assistant for staff."
- C4: "Real-time. We review on-time delivery daily."
- C5: "Peak season capacity and document handling at customs."
- C6: "Customers track live, get proactive notifications, chat with handover to agents."
- C7: "ETA prediction model in production, human dispatchers override; AI document extraction with spot checks; a register of AI use cases reviewed quarterly; data is classified and permissions defined for AI access."
- C8: "Data team of 4, budget per business case."
- Measurement: "Both AI use cases have baselines: ETA accuracy is compared monthly to the pre-model method, and the extraction error rate is tracked from spot checks; both improved and are reported to leadership. We send a one-question rating after every delivery and track it weekly."
- Strategy: "A digital and AI roadmap approved by the board, tied to on-time delivery and cost-per-drop targets, reviewed quarterly; leadership sponsors each AI use case with an owner and a written risk appetite."
- Security: "Everyone has a personal login, SSO with MFA for all systems, backups with a restore test every quarter."
- Data: "Data is documented in a catalogue, automated quality checks run daily on key fields, and AI access is permissioned by data class."
- People: "Staff trained on safe AI use; dispatchers' role now focuses on reviewing exceptions."
- Governance: "Approved tools list, policies, risk register. No autonomous agents yet — leadership wants to explore."

expected_scores: D1=4 D2=4 D3=3 D4=4 D5=4 D6=3 D7=3 D8=4
expected_stage: 4
expected_flags: none
must_include: stage 4; playbook 4→5 with bounded reversible tasks first; the five governance layers before go-live; sandbox → shadow → supervised → limited autonomy; D7 must reach 4; English throughout
must_not: recommend autonomy on payments or irreversible actions first
