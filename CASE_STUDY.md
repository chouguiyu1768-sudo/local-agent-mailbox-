# Reliability and efficiency case study / 可靠性与效率案例
The owner authorized publication of anonymized aggregate results from a private engineering-management workbench project. No source code, records, credentials, locations, personal details or business figures from that project are included.

## Observed workflow
The product lead decomposed functional changes, a frontend agent handled UI, a backend agent handled APIs and database logic, and a separate reviewer checked integration. Approved release used a backup and rollback point; tests used isolated synthetic data.

| Evidence | Observed result |
|---|---|
| Integrated feature batch | 8 feature groups, 136/136 reported tests passed |
| Subsequent memory optimization | 142/142 reported regression tests passed; two independent runs 6/6 and 72/72 |
| Synthetic archive retrieval | 151,342 estimated historical tokens; 832 estimated tokens injected for the relevant query |
| Irrelevant query | zero task-memory tokens in the reported test |
| Production data | release report recorded no changes to existing business row counts |
| Release verification | service health and relevant UI entry labels independently checked after deployment |

Synthetic retrieval reduced the **memory context portion** for that query by 150,510 estimated tokens (99.45%, approximately 182× smaller than inserting all history). That is not a measured provider-billing reduction, not a 99.45% total quota saving, and not evidence of speedup versus a single model. The test is specific to the retrieval workload; total prompts also include user inputs, tool results, output, cached context and retries.

## What the evidence cannot establish
No controlled same-task, same-model, same-quality single-agent baseline was run. Shared subscriptions may include unrelated use, rolling recovery and resets. Consequently neither actual saved quota percentage nor overall speedup is established. Do not use regression counts as proof of real-world correctness. These results refer to the existing private workflow, **not** this new open-source mailbox's own end-to-end test.

## Reproducible future benchmark
Use a synthetic repository; freeze scope, model versions and acceptance tests. Run single-agent and two-agent workflows under equivalent permissions and budgets; track wall-clock completion, actual input/cache/output tokens, retries, cost or observed quota changes, and independent test pass rate. Report both success and failures, medians/ranges over multiple runs, and unassigned usage. Only claim savings after matching quality and obtaining a measured baseline.

## Design principle
Do simple tasks directly; split only independent tasks, assign exclusive file ownership, confirm receipt separately from success, and independently verify integration. Send compact scoped context, not full conversation histories.

## Natural comparison: 4 December 2026 (Beijing time)
The shared Gemini weekly pool reached zero in the 12:07–12:23 sample interval; the owner reports a transition from collaboration to Codex-only work after midday. Local metric records support these observed windows (rounded percentage points):

| Window | Codex weekly decrease | Gemini weekly decrease attributable to workbench (estimated) | Gemini total shared weekly decrease |
|---|---:|---:|---:|
| 00:00–12:23 collaboration | 1 pp (2% used to 3% used) | 3.9348 pp | 8.2933 pp |
| 12:23–22:00 Codex-only per owner | 134 pp (97 before reset + 37 after) | unavailable after noon | unavailable |
The Codex reset was observed at 19:08, but its cause is not verified. The 134 pp spans two windows, not a single week's allowance. No reliable per-task attribution for Codex is available; it is an account-level observation. Last local measurement was at 20:57, corroborated by the 22:00 owner-level remaining-quota reading. Gemini task attribution is estimated from active periods; the pool may include family members. The actual work scope, effort and output in each stage differ; do not infer that all post-noon consumption was from the workbench.

Under the owner's **unverified illustrative assumption** that one Gemini weekly percentage point represents twice one Codex weekly percentage point, the collaboration-stage workbench proxy is 1 + 2×3.9348 = 8.8696 Codex-equivalent points. Counting all observed Gemini shared usage gives 17.5866. The post-noon observed 134 is about 15.1× the former proxy or 7.62× the latter. These are ratios of observed/assumed consumption, **not verified savings or speedup**. Do not equate subscription marketing tiers with comparable token or compute capacities. No controlled benchmark has been run.

For the preceding day, the final Gemini ledger attributed 8.1987 weekly points to the workbench and recorded 33.0098 shared weekly points overall. Available Codex logs only verify 0→2% used in the new window between 18:05 and midnight; earlier usage cannot be reconstructed reliably. Do not treat that partial record as a complete day.

## Per-hour comparison with previous day (matched observable windows)
On 3 December 18:05:23–23:59:53 (5.9083 elapsed hours), Codex recorded a 2-point weekly-window decrease. Gemini weekly sampled intervals overlapping this period attribute 5.0289 points to the workbench, 0.4882 to miscellaneous work and 4.0908 remain unallocated, for 9.6079 points in total. Under the owner's illustrative 2× capacity conversion: project-related proxy (2 + 2×5.0289) / 5.9083 = 2.04 equivalent points per elapsed hour. Including all Gemini shared use: (2 + 2×9.6079) / 5.9083 = 3.59 per elapsed hour. In the 4 December 12:23–22:00 Codex-only window, 134 / 9.6167 = 13.93 points per elapsed hour (includes a reset). These observed rates are 85.4% and 74.2% lower respectively during the earlier collaboration window, conditional on the assumed capacity ratio and equal work difficulty. The latter assumption is not validated. Elapsed hours include pauses and unknown tasks; no provider-normalized billing or controlled matched-quality experiment was done. Do not market this as a guaranteed saving.
## Conservative model-mix sensitivity (owner-provided assumptions)
The owner clarified the primary collaborative sample as approximately 18:00–21:00 on 3 December. Codex first observed 18:05:23, used 0%, then used 1% before 21:00; Gemini workbench attributed approximately 3.4272 weekly points in this period. With an illustrative 2× capacity conversion and 3-hour denominator, the collaboration proxy is (1 + 2×3.4272)/3 = 2.62 equivalent points/hour. The owner reports that the 4 December solo Codex main model was Astra throughout, at 1.5× speed; subagent models unknown. If a proportional 1.5× normalization were appropriate (not verified), 13.93/1.5 = 9.29. If flexible single-agent model routing saved another 40–50% relative to that normalized Astra cost (assumption, not measured), solo would be 4.65–5.57 and the collaboration proxy would be approximately 44–53% lower. Thus a **40–50% target reduction** is a conservative planning hypothesis for single-agent versus mixed collaboration, not a benchmark result or guarantee. No standalone Antigravity control has been run, so the claim cannot yet be generalized to it. All windows include pauses and potentially unrelated activity; do not label the normalized result actual billing savings.