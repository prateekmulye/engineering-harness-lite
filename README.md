# Engineering Harness Lite
A clean, project-scoped Codex starter. No Agilent data, integrations, external actions, or automatic deployment. Compare [Agent Jig](https://github.com/prateekmulye/agentjig), [Blender GPU MCP](https://github.com/prateekmulye/blender-gpu-mcp), and [Spec Kit](https://github.com/github/spec-kit/blob/main/docs/integrations/codex.md/). Spec Kit is useful for specs and tasks; use this smaller role-and-gate layer by itself first. None is certified for your employer.
 
## Start here
1. After your employer approves the intended tooling and data scope, unpack into a fresh directory. Inspect every file. Open that directory as a Codex project in the approved account. Leave network off and external connectors disconnected for the synthetic pilot. Use the supported client sandbox and approval settings; don't assume instructions enforce permissions.
2. Start a new Codex session: “Read AGENTS.md and projects/scheduling.md. Run only Discovery and Design. Use requirements and architect; show me the unresolved decisions and stop before Build.”
3. Review the named constraints and decide on the interface. Write a decision in the project file. Give each engineer an explicit directory or worktree and the same reviewed contract; do not let them edit a shared interface in parallel. Without isolated scopes, work sequentially.
4. Ask the verifier to review the resulting candidate in a separate context. From the project root, `python3 -m unittest discover -s tests -v` checks the example. It does not authenticate your team or test the Codex runtime.
5. Only after a successful pilot: add a second project file for Gemba and use the same role files. Move the starter into your own approved Git host only if permitted. Nothing here connects email or changes schedules. 

The coordinator is the main Codex session. It dispatches explicit tasks rather than running continuously. On an approved work account, confirm project agents and skills are available before delegating; otherwise paste the role instructions into separate sessions. A session cannot grant itself permissions or run its way around organizational controls.

