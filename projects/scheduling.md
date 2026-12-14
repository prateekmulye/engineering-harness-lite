# Scheduling pilot (fictional, proposal only)
Objective: assign jobs to compatible machines before their due slots when possible; otherwise explain why not. No writeback and no external data. Use stable tie-breaking, never infer a missing qualification.
 
- S1: A machine cannot overlap two proposed jobs.
- S2: An incompatible job is marked unassigned with a reason.
- S3: Output is a proposal only. Repeat input gives repeat output.
 
Decisions to bring to Prat: What priority wins if not all jobs fit? Who can approve an override? Which sources are authoritative later? No decision is assumed.
 
## Decision log
No implementation or release approval yet. Record date, reviewer, candidate/criterion revision, decision and rationale here.

