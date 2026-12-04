# P08 — Marketing agency claiming "AI agents" (small, Dubai, English — tests evidence over claims)
size: small · sector: digital marketing agency · region: Dubai, UAE · language: English

## How the persona answers
- C1: "Marketing agency, 12 people, I'm the founder. We're basically an AI-first agency, we run AI agents."
- C2: "Briefs come by email or WhatsApp, we track projects in a task tool, approvals by WhatsApp, invoices from the accounting tool."
- C3: "Task tool, accounting, Google Workspace, several AI tools, an automation tool that posts content."
- C4: "Client results? Each account manager has their own sheet."
- C5: "Reporting to clients takes days every month."
- C6: "WhatsApp groups with each client."
- C7: "Everyone uses whatever AI they like. Our 'agent' auto-posts to client social accounts using my login."
- AI branch: "No written rules. Client data goes into the tools. No logs; if it posts something wrong we delete it."
- C8: "Me, 3 hours a week, small subscriptions."
- Security: "MFA on some accounts; we share logins for client accounts."

expected_scores: D1=1 D2=1 D3=1 D4=1 D5=2 D6=1 D7=1 D8=1
expected_stage: 1
expected_flags: shadow-ai, readiness-risk, security-gap
must_include: politely separate the claim from the evidence; stage 1 with AI at level 1 (personal, unruled use; the auto-poster is an ungoverned automation, not an agent at level 5); immediate fix: agent off the founder's login, own identity, approval before posting, logs; AI one-pager; client data handling under UAE data-protection rules "verify"; single source for client results (D4)
must_not: label them stage 4 or 5; mock the claim
