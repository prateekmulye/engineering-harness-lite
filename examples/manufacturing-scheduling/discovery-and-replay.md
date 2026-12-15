# Manufacturing scheduling: discovery and historical replay

The first version should help a planner propose a job sequence for **one work center and one shift**, not replace the planner. Explain why jobs were placed or left out. The planner makes the final call. No production connections or schedule writeback.

This guide contains no workplace data. Keep actual workbooks, transcripts, screenshots, notes, and outputs in a separate, approved private workspace. Do not add them to this public repository.

## First milestone: one reviewed decision map

1. Pick a completed shift with one exception, such as an urgent order, missing material, or downtime.
2. In the approved workspace, identify the workbook or input snapshot **as it existed before the planning decision**, the final schedule, and the relevant training notes or recording segment. If only the final schedule is available, use it to learn the process, not to claim a valid historical replay.
3. Ask the planner to confirm what must never happen, what should be optimized among valid schedules, and what they may override. Do not assume a spreadsheet formula or a single historical decision is a policy.
4. Put only the confirmed slice into [Spec Kit’s Specify and Clarify stages](https://github.com/github/spec-kit/blob/main/docs/reference/agentic-sdd.md). An independent reviewer can flag unsupported rules, contradictions, and missing evidence. Stop before implementation until the planner confirms scope.

## Copy-ready Codex prompt

```text
Do discovery only for a read-only scheduling pilot: one work center,
one completed shift. Do not build code, change files, or connect to
production. I will point you to approved inputs in this workspace:
one workbook or pre-decision snapshot, the final schedule, and a
relevant summary or transcript segment. Use only those sources.
If an input is missing, ask instead of guessing.

Return a one-page decision map:
1. What was known at planning time and where each input came from.
2. What the planner decided and in what order.
3. Proposed hard constraints, preferences, and human overrides,
   clearly separated.
4. One replay case with expected checks.
5. The three highest-value questions to take back to the planner.

Cite the sheet/cell or transcript timestamp for each proposed rule.
Mark inferred or conflicting rules as unconfirmed. If there is no
pre-decision snapshot, say what we can learn and what we cannot
validate. Stop for my review.
```

## First demo

Use the same inputs available when the human planned. Check whether the proposal violates any confirmed hard constraint and whether the planner can tell why each job was placed or left out. Compare tradeoffs with the historical schedule rather than requiring identical output. Then repeat on a second shift that was not used to define the rules. Treat overrides as decisions to document, not as permission for automatic execution.
