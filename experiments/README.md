# Experiments

Small scripts and outputs used for independent verification live here and are committed:

- `fidelity_check.py` / `fidelity_check.json` — shows SGLang v0.5.23's `_flatten_tool_output`
  joins text parts with an empty separator and drops `input_image`/`input_file` parts.
- `minimal_check.py` / `minimal_check.out` — 18-line cheap substitute check that distinguishes
  Codex 0.150.0 (accepted) from 0.151.0 (`schema_reject`) in under a second.
- `pair.jsonl` / `pair_adapters.csv` — independent 0.150.0 vs 0.151.0 real-client reproduction.
- `negative_claim.jsonl` — 0.142.5 / 0.143.0 plain vs duplicated-namespace negative claim.
- `v180.jsonl` — 0.180.0 confirmation.
- `incident_meta_1.jsonl`, `incident_meta_2.jsonl` — GitHub incident metadata extracts.
- `gh_issue_meta.py`, `gh_meta2.py` — HTML metadata helpers.
- `web/` — saved source-page notes used during verification.

Not committed (too large or third-party clones, reproducible from public sources):

- `clients/` (~2.3 GB) — extracted `@openai/codex` Linux binaries (0.142.5, 0.143.0, 0.150.0,
  0.151.0, 0.180.0).
- `npm/` (~23 MB) — npm registry metadata (`codex_registry.json`).
- `sglang-git/` (~106 MB) — blobless SGLang clone used for PR history.
- `compatcanary/`, `mcs/` — cloned competitor repositories used for coverage comparison.

The kit itself verifies binary hashes against `agent-upgrade-replay/packages.sha256`.
