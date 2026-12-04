# Tool categories by stage — vendor-neutral

**Last reviewed: 2026-12.** Recommend **categories first**. If the user wants names, give **2–3 options** per category with one line on fit, and always add: "verify current features, price, local compliance (e-invoicing, Arabic, data location) and that it fits your process." The example names below are common options, **not endorsements and not a complete list**; Digital Age has no commercial tie implied by any of them. Never present one brand as "the answer".

## Selection checklist (use before naming any tool)
1. Does it fit the **mapped** process (not a demo scenario)?
2. Local compliance: e-invoicing listing where required, Arabic interface/invoices, data location acceptable under local law.
3. Can you **export all your data** easily? (avoid lock-in)
4. Integrates with what's already in use (accounting, WhatsApp, payments)?
5. Total cost: subscription per user + implementation + training + time.
6. Local support/partner availability and language.
7. Admin controls: personal accounts, MFA, role-based access, audit log.

## By stage

### Stage 0 → 1 (records)
| Category | Purpose | Tier | Example options |
|---|---|---|---|
| Cloud workspace & spreadsheets | One shared home for records | 1 | Google Workspace, Microsoft 365 |
| Cloud storage & scanning | Documents off paper | 1 | Google Drive, OneDrive, phone scanner apps |
| Business messaging | Separate business number, labels, quick replies | 1 | WhatsApp Business app |
| Password manager + MFA | Personal accounts, no shared passwords | 1 | Bitwarden, 1Password, built-in authenticator apps |

### Stage 1 → 2 (processes)
| Category | Purpose | Tier | Example options |
|---|---|---|---|
| Forms & structured sheets | Intake with statuses | 1 | Google Forms/Sheets, Microsoft Forms/Lists, Airtable |
| Accounting + e-invoicing | Compliant invoicing, receivables | 2 | Saudi: Qoyod, Daftra, Wafeq; international with local editions: Zoho Books, Odoo, Microsoft Dynamics 365 Business Central (verify ZATCA listing) |
| POS / commerce | Retail & F&B sales, stock | 2 | Saudi/GCC: Foodics (F&B), Rewaa (retail), Salla or Zid (online stores); international: Shopify, Odoo POS |
| Booking / scheduling | Appointments, resources | 2 | Sector-specific booking or clinic systems; generic schedulers |
| CRM / pipeline | Leads, follow-ups, quotes | 2 | Zoho CRM, HubSpot, Odoo CRM |
| Task / project / job tracking | Jobs, field work, projects | 2 | Trello, Asana, monday.com, ClickUp; construction-specific tools for larger contractors |
| Payment links & gateways | Digital collection | 2 | Local gateways supporting mada/Apple Pay and payment links (compare 2–3 licensed providers) |
| HR & payroll | Attendance, payroll, government links | 2 | MENA: Jisr, ZenHR, Bayzat (verify integration with local wage-protection/insurance portals) |

### Stage 2 → 3 (integration & data)
| Category | Purpose | Tier | Example options |
|---|---|---|---|
| Integration / automation | Remove manual bridges | 2 | Zapier, Make, Power Automate, n8n (self-hosted option) |
| BI / dashboards | Live numbers for decisions | 2 | Looker Studio, Power BI, Metabase |
| ERP / unified platform | One end-to-end backbone (only when process is mapped) | 3 | Odoo, Zoho One, Microsoft Dynamics 365, SAP Business One, Oracle NetSuite; large: SAP S/4HANA, Oracle Fusion |
| Customer self-service | Portals, tracking, online booking/ordering | 2–3 | Features of the CRM/commerce/booking platform; customer portals |
| WhatsApp Business Platform | Automated notifications, integrated inbox | 2 | Via official business solution providers (compare 2–3) |

### Stage 3 → 4 (AI-enabled)
| Category | Purpose | Tier | Notes |
|---|---|---|---|
| Business AI assistants | Drafting, analysis, research with admin controls | 2 | Business/enterprise plans of ChatGPT, Claude, Gemini for Workspace, Microsoft Copilot — check data-use terms, data location, admin controls |
| AI features in core systems | AI inside CRM, accounting, helpdesk, BI | 2 | Prefer embedded features in tools already used over new tools |
| Document extraction | Invoices, forms, contracts into structured data | 2–3 | Check accuracy on Arabic documents with a pilot |
| Customer-service AI | Draft replies, routing, chat with human handover | 2–3 | Must support escalation to a person and disclosure |

### Stage 4 → 5 (agentic)
| Category | Purpose | Tier | Notes |
|---|---|---|---|
| Agent platforms & frameworks | Agents that act across systems | 3 | Require per-agent identity, permission scopes, logs, kill-switch |
| Connectors / APIs (e.g. MCP-style connectors) | Controlled access to data and actions | 3 | Least privilege; separate test and production |
| Monitoring & audit | Observe agent actions, errors, overrides | 3 | Logs retained per policy; alerting |
| Identity & access management | Agent identities, secrets management | 3 | No shared human credentials |

## Build vs. buy (medium and larger)
Buy/configure for standard processes (accounting, HR, CRM). Build only for what differentiates you or where no product fits — and only with a team that can maintain it. Always own your data and integrations.
