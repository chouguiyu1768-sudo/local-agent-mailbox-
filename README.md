# Local Agent Mailbox / Codex × Antigravity 协作桥
A small, local-only task handoff tool for ordinary project work. Python 3.10+; SQLite; optional official MCP Python SDK. No automatic remote execution, credential extraction, shell command tool, network service or quota workaround.

## Setup
Clone into a folder you control. Create a virtual environment in that folder and install requirements. Run `python -m unittest discover -s tests -v`. Choose a fresh absolute path for a shared SQLite DB **outside real repositories**. Run `python bridge.py --db /absolute/path/mailbox.sqlite health`.

Use each client's normal MCP configuration to register the **same** absolute database path, different role argument, and absolute Python interpreter and mcp_server.py paths. The skill plugin manifests are included for each client. MCP wiring is intentionally configured separately so both installations use the exact same mailbox and different identities. The config generator `python configure.py --db /absolute/path/mailbox.sqlite` prints both configs; merge only the new entries into your existing settings, don't overwrite other servers. Install the skill plugin or copy skills/agent-team into each client's documented skills location. The two clients need to be installed and authenticated independently; local CLI tools do not provide offline model inference.

- Codex: https://developers.openai.com/plugins/build/plugins
- Antigravity: https://antigravity.google/docs/cli/mcp/
- Both official CLI capabilities: https://developers.openai.com/blog/codex-as-a-platform and https://antigravity.google/docs/cli/headless/

## Handoff
In Codex ask it to propose a project task to Antigravity via send_task. Review proposed contents with `python bridge.py --db <db> list`, approve the specific ID yourself:
`python bridge.py --db <db> approve <id>`.
In Antigravity ask it to check inbox, claim the approved task, do the scoped work, and report results. In Codex read status. Reverse roles for the other direction. A claim is ACK, not success. Only human operator approves/cancels. No background execution or remote control; a client must be running/used to take a task. An approved task can have at most one delegation level, and duplicate IDs are idempotent if identical. SQLite prevents double claims. If a client crashes after claim, inspect its changes before cancelling; don't automatically rerun. Never share a mailbox beyond one trusted local OS user; it is not a multi-tenant permission boundary. Keep record contents minimal and do not include private credentials.

## Verification
The test suite simulates both agents as independent mailbox clients and checks states, duplicate IDs, concurrent claiming, role checks, parent depth, cancellation and persistence. It does not prove native model or plugin installation compatibility. For your own setup, run a harmless native-client handshake in both directions before relying on it. The prior private workflow was used on a real workbench project; this public reimplementation passed 9 local protocol/queue tests.

## Case study
[Anonymized observed reliability and context reduction; no invented quota savings](CASE_STUDY.md).

## Current validation status
Windows: 8 local queue tests and 1 real MCP stdio two-client protocol test passed with SDK 1.30.0. Native Codex/Antigravity UI and CLI integration have not yet been verified. Not a fully unattended scheduler; human approval and each client's normal permissions are deliberately retained.

## Estimated benefit (hypothesis, not measured)
For similar project work, target approximately **40–50% lower equivalent quota consumption** through cross-model routing and compact context, based on the anonymized natural comparison and conservative sensitivity assumptions in [CASE_STUDY.md](CASE_STUDY.md). This is not a guaranteed saving or a controlled standalone Codex/Antigravity benchmark; standalone Antigravity is untested.
## Runtime availability
For background collaboration, the corresponding Codex and Antigravity CLI clients or supported background services must be running or available to launch, with legitimate authentication, network and model allowance. Closing a visible terminal is fine only if its background process remains alive. If the machine sleeps, a client exits or quota expires, messages stay in the local mailbox until the receiving client resumes. The current prototype requires explicit human approval and a receiving client to check its inbox; it does not itself start or keep the clients running. Do not confuse installing the plugin with an always-on model service.