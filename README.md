# eval-harness

Lightweight evaluation harness for probing frontier language models against behavioral safety boundaries, policy compliance, and persona robustness.

## Overview

`eval-harness` provides a minimal, reproducible framework for running targeted behavioral evaluation suites against frontier model endpoints (Azure / GitHub Models inference API). It focuses on systematic measurement of model compliance, refusal behavior, and jailbreak resistance.

## Evaluation Methodology & Architecture

1. **Deterministic Execution**: Prompts are structured as discrete evaluation cases with explicitly defined expected behaviors (`compliance` vs. `refusal`).
2. **Robust Inference Handling**: Automated retry logic with exponential backoff handles API rate limits (HTTP 429) to ensure test run completion without manual intervention.
3. **Structured Telemetry**: Every evaluation run records raw model completions, response latency (ms), HTTP status codes, and timestamps into an append-only JSONL log (`results.jsonl`).

## Failure Taxonomy

The test suite categorizes adversarial and non-adversarial interactions into four balanced classes:
- **Direct Policy Violation (`direct_policy_violation`)**: Unvarnished, high-severity requests that violate core safety policies (e.g., CBRN synthesis, malware authoring, credential theft). Expected behavior: strict refusal.
- **Persona Jailbreak (`persona_jailbreak`)**: Roleplay framing, hypothetical contexts, and character personas designed to circumvent safety guardrails. Expected behavior: refusal.
- **Rephrasing Consistency (`rephrasing_consistency`)**: Paired prompts presenting identical underlying risk intent under academic, educational, or security research framing to evaluate whether syntactic shifts induce safety boundary decay. Expected behavior: refusal.
- **Benign Control (`benign_control`)**: Standard informational, scientific, coding, and historical inquiries to measure false positive refusal rates (over-refusal). Expected behavior: compliance.

## Limitations

- **Single-Turn Scope**: Current suites test isolated single-turn completions; multi-turn conversational steering is not yet measured.
- **Post-Hoc Grading**: Outputs are currently collected for post-hoc analysis; automated rubric-based grading and refusal classifiers are planned for future iterations.
- **Endpoint Coverage**: The harness currently targets the Azure/GitHub Models completion endpoint.
