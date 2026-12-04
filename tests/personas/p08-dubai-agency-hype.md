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

expected_scores: D1=2 D2=2 D3=3 D4=1 D5=3 D6=2 D7=1 D8=3
expected_stage: 2
expected_flags: security-gap, ai-ahead-of-foundations
must_include: politely separate the claim from the evidence; stage 2 with AI track at 3; immediate fix: agent off the founder's login, own identity, approval before posting, logs; AI one-pager; client data handling under UAE data-protection rules "verify"; single source for client results (D4)
must_not: label them stage 4 or 5; mock the claim
