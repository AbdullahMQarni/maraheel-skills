# Sector Lens — works for ANY sector

Maraheel must work for **any** sector the user describes — a dental clinic, a cement factory, a law firm, a wedding-hall business, a mosque endowment (وقف), a car-rental branch, a software house, a farm, a school, a ministry department. The packs at the end are **examples only**. Never force a user into the nearest pack; build a lens for their actual sector.

## Build the lens (silently, after C1–C2)
Fill these seven slots from what the user said plus your general knowledge. Where unsure, ask one short question or mark as unknown.

1. **Unit of work** — the thing that flows through the business: order, job, project, patient visit, shipment, case, booking, student, application, batch, contract, ticket. Use this word in your later questions and in the plan.
2. **Value chain** — the 4–7 steps from demand to cash (or to service delivered, for public/nonprofit): e.g. enquiry → quote → approval → execution → handover → invoice → collection.
3. **Core record types** — what must be recorded reliably: customers/beneficiaries, items/stock, assets, staff schedules, cases, contracts, prescriptions…
4. **Sector system category** — the specialized software type this sector usually runs on (e.g. clinic management/EMR, POS, field-service management, TMS/WMS, LMS/SIS, MES, practice management, property management). Name the category, not a brand.
5. **Regulation and sensitive data** — licences, inspectors, sector regulators, and sensitive data types (health, financial, children, biometrics, IDs, legal privilege). Combine with `regions.md`. Name the authority type; tell them to verify.
6. **Sector KPIs** — 3–5 numbers that matter in this sector (e.g. occupancy, no-show rate, on-time delivery, gross margin per job, days-to-collect, yield, scrap rate, first-contact resolution, enrolment conversion).
7. **Rhythm and risk** — seasonality/peaks (Ramadan, Hajj/Umrah, summer, school year, year-end), field vs. office work, cash-flow pattern, safety-critical steps.

Then use the lens to:
- phrase questions in the sector's language ("walk me through the last patient visit from booking to the insurance claim");
- pick the right playbook steps and tool categories;
- pick sector-relevant AI use cases and their risk level;
- choose 2–3 sector KPIs as "how you'll know it worked" alongside the baseline.

If the sector is unusual, say so briefly and ask the user to correct your value chain: "I'll assume your work goes A → B → C → D — is that right?" Their correction improves everything after it.

## Example packs (illustrative, not limits)

**Clinics / healthcare** — unit: patient visit · chain: booking → reception → consult → orders/prescription → billing/insurance claim → follow-up · system: clinic management/EMR, insurance-claims integration where required · sensitive: health data (strictest handling; legal/compliance review before any AI touches records) · KPIs: no-show rate, wait time, claim rejection rate, revisit rate · AI: low-risk first (scheduling reminders, drafting non-clinical messages); clinical use only under professional and regulatory oversight.

**Contracting / construction** — unit: project / job · chain: tender → BOQ/quote → contract → procurement → site execution → progress claims → handover → retention collection · system: project/job costing, field reporting, document control · sensitive: contracts, pricing, IDs of labour · KPIs: margin per project, variation orders captured, days-to-collect, schedule slippage · AI: drafting reports from site photos/notes, extracting from tenders, cost-variance alerts.

**Retail / e-commerce** — unit: order / basket · chain: stock-in → listing → sale (store/online) → payment → fulfilment → returns · system: POS, e-commerce platform, inventory · sensitive: payment data (never store card data yourself) · KPIs: stock-outs, inventory turnover, conversion, return rate, repeat purchase · AI: demand forecasting, product descriptions, customer-service drafting.

**Restaurants / F&B** — unit: order / cover · chain: purchasing → prep → order (dine-in/delivery apps) → kitchen → payment → reviews · system: POS + kitchen display + delivery-aggregator integration + inventory/recipe costing · regulation: municipality/food-safety licences · KPIs: food cost %, waste, ticket time, aggregator commission share, review rating · AI: menu engineering, review summarization, prep forecasting.

**Logistics / transport** — unit: shipment / trip · chain: booking → dispatch → pickup → transit → delivery/POD → invoicing · system: TMS/WMS, fleet tracking · KPIs: on-time delivery, cost per trip, empty km, POD turnaround · AI: route and load optimization, ETA prediction, document extraction.

**Professional services (law, accounting, consulting, engineering offices)** — unit: case / engagement · chain: lead → proposal → engagement letter → work → review → billing → collection · system: practice/case management, time tracking, document management · sensitive: client confidentiality/legal privilege · KPIs: utilization, realization, WIP days, days-to-collect · AI: drafting and research with strict confidentiality rules and mandatory professional review.

**Education / training** — unit: student / enrolment · chain: enquiry → registration → payment → delivery → assessment → certificate · system: SIS/LMS · sensitive: minors' data · KPIs: enrolment conversion, attendance, completion, fee collection · AI: content preparation, tutoring support under policy, admin automation.

**Manufacturing** — unit: work order / batch · chain: forecast → purchasing → production → QC → warehouse → dispatch → invoicing · system: ERP/MRP, MES, maintenance management · KPIs: OEE, scrap, on-time-in-full, inventory days · AI: predictive maintenance, visual QC, demand planning.

**Government / public service** — unit: application / request / case · chain: submission → verification → processing → decision → delivery → feedback · system: case management, e-services portal, integration with national platforms · sensitive: citizen data, data classification levels · KPIs: processing time, first-time-right rate, channel shift to digital, satisfaction · AI: request triage, document extraction, citizen-response drafting under human review and official AI policies.
