Harbor & Pine | Updated 90-day enablement plan
Supplier quote comparison is the only use case identified for deployment on the discovery call. Operations shift-handoff drafting is a working assumption. Faria will confirm it with Dana and Marcus by day 15 before any workflow-specific lab, build, or pilot begins. Operations baseline measurement and office hours proceed either way. Finance’s month-end close stays on the roadmap for later discovery.
Rollout and ownership
| When | Work | Accountable lead |
|---|---|---|
| **Days 1–15** | Establish weekly active usage across teams, including Operations’ 400 seats. Validate Procurement’s three-hour quote comparison baseline with timed samples. Map the email, Drive, and Oracle workflow and agree on audit and approval requirements. Ask Dana and Marcus to confirm shift-handoff drafting as the second use case and identify an Operations owner. | Faria coordinates. Dana owns the Procurement baseline. Priya owns security requirements. Dana and Marcus confirm the second use case. |
| **Days 16–30** | Train the six Python developers on the API and build the quote comparison draft. Run the buyer lab with representative quotes. Start Operations office hours using examples employees bring. If Dana and Marcus confirm shift handoffs, scope the workflow with the Operations owner and schedule its lab and pilot. If they decline or defer, use office hours to surface other candidates for a decision by day 30. | Sam and Priya’s team lead the build. Dana leads buyer enablement. Faria runs Operations office hours. |
| **Days 31–60** | Pilot quote comparison with buyers. Measure end-to-end time, including review and corrections, and test audit and approval controls. Run a second workflow lab and pilot only after the use case is confirmed and Priya approves pilot access. Continue Operations office hours. | Dana leads the quote pilot. Priya reviews controls. The designated workflow owner leads any approved second pilot. |
| **Days 61–90** | Release workflows that meet the production criteria. Review adoption and exceptions weekly. Give Marcus a day-90 readout covering verified buyer hours saved, weekly active rates by team, production status, and security exceptions. If the second workflow falls short of production, record the gap against the two-workflow target and the next decision. | Faria owns the readout. Dana validates savings. Priya signs off on release and security results. |
Training agenda by audience
| Audience | Session | What participants practice |
|---|---|---|
| **Procurement buyers and managers** | **75-minute quote comparison lab** | Compare sample email and PDF quotes, verify prices, currencies, and lead times against the originals, correct ambiguous fields, and approve the comparison before entering it in Oracle. Managers practice timing the full workflow. |
| **Operations supervisors and champions** | **Recurring office hours** | Bring real tasks and adoption blockers, practice on approved examples, and identify workflows worth evaluating. Schedule a shift-handoff lab only if Dana and Marcus confirm the use case. |
| **IT Security and six Python developers** | **Two 90-minute API labs** | Make a first API call, extract structured quote fields with source references, set up scoped access and audit records, and test controls against unapproved Oracle writes and external sends. |
| **Legal** | **30-minute walkthrough and Q&A** | Review what the quote workflow can access, what gets logged, and how a reviewer catches an unsupported answer. Capture concerns and assign follow-up owners. |
| **Finance and executive sponsors** | **30-minute measurement briefing** | Agree on how to measure buyer hours saved, weekly activity, and production readiness. Record the six-business-day close baseline for future discovery. |
Day-90 success metrics
| Metric | Target and evidence |
|---|---|
| **Weekly active seats** | Reach **60%**, up from **41%**. At 1,200 seats, that’s about **720 weekly active users**, up from about **492**. Report active and assigned seats by team, including the Operations baseline established by day 15. |
| **Buyer hours saved** | Use **one hour saved per completed comparison** as a proposed target against the three-hour baseline. Include review, corrections, and Oracle entry. Report the measured sample size, completed volume, and verified hours saved. |
| **Production workflows** | Aim for **two live workflows** in routine use, each with a named owner, documented review steps, and security sign-off. Track the second workflow’s confirmation and release status against that target. |
| **Security exceptions** | Record **zero security exceptions** through day 90. Reconcile production runs with audit records and review blocked attempts or missing records with Priya. |
Risks and controls
| Risk | Response |
|---|---|
| **The second use case remains unconfirmed or slips** | Get a decision from Dana and Marcus by day 15. If shift handoffs are declined or deferred, bring forward another candidate by day 30. Start workflow-specific training and piloting only after confirmation, and flag any impact on the two-workflow target. |
| **Operations adoption stays low** | Establish the baseline by day 15, keep office hours running regardless of workflow selection, and use weekly team-level activity to focus coaching. |
| **Buyers trust incorrect extractions** | Link critical fields to the source, flag ambiguity, and require buyer review. Track errors and rework alongside time savings. |
| **Unauthorized actions or incomplete audit records** | Scope the pilot to approved email and Drive sources. Keep Oracle entry and external sends manual during the pilot. Require explicit human approval before any future agent action in either system, and log which sources were accessed, what was produced, and who reviewed it. |
| **Training feels generic or Legal remains hesitant** | Use representative Procurement examples and bring Operations’ own tasks into office hours. Give Legal a focused walkthrough of data access, auditing, and human review. |
| **Savings are hard to defend** | Time comparable cases from source review through Oracle entry. Include corrections and report sample size so Marcus can assess the result. |