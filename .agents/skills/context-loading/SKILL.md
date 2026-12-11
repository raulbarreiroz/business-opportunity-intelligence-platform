---
name: context-loading
description: Recover authoritative repository context before work.
---
Read AGENTS.md and linked context, task and ADRs. Verify base, HEAD, working tree and PR state. Summarize scope, constraints and blockers; stop on contradictions.

Use incremental repository inspection protocol for broad reviews; freeze revision, load bounded batches and verify checkpoint before resuming.

## Execution profile selection
Identify the active technology/provider and applicable execution profile. If absent, record EXECUTION_PROFILE_MISSING and evaluate capabilities, cost, privacy, recovery and validation before relying on provider-specific assumptions. Continue provider-neutral HAEF activities where controls can be satisfied; block only affected activities. Do not inherit OpenAI-specific quotas or allocation rules for other providers.
