# Agent Upgrade Check · Research replay

Exploratory local interoperability experiment, 24 December 2026. See the separate founder note for the market argument.

## Quick review

From this directory, run `python3 verify.py`. Python 3.12 is sufficient for checking the included observations. Review `adapters.csv` for each version and `controls.csv` for the format experiment. This verifies the recorded relationships. The following sections describe independent regeneration.

## What happened

The frozen panel has 14 Linux x86-64 Codex CLI releases. The real executable ran in noninteractive read-only mode in a fresh directory. A Python server on 127.0.0.1 scripted the Responses messages. The fixture model name is only a label. There was no API key, LLM judge, inference or production traffic. A local stdio MCP server provides one lookup returning a fixed marker. The test handles either immediate advertisement of the tool or discovery through a scripted tool search. Search support is part of this test setup. Interactive UIs, logins, OS-specific behavior and cloud configurations are outside scope.

Each CLI ran three repetitions per case. Cases were chosen after exploratory trials. Repetitions test consistency. They are not independent incidents. Only the 180 sessions in observations.jsonl are counted. Earlier exploratory runs and checks of the kit are excluded.

| Case | Sessions | Result |
|---|---:|---|
| text | 42 | All returned scripted OK |
| mcp_split | 42 | Namespace as advertised and separate lookup name. All returned the marker. |
| mcp_flat | 42 | Combined name mcp__fixture__lookup. All reported unsupported call. |
| mcp_bare | 42 | Lookup name alone. All reported unsupported call. |
| plain | 6 | Direct update_plan on 0.142.5 and 0.143.0. All returned Plan updated. |
| self | 6 | Namespace also set to update_plan. All reported unsupported call. |

The mock always finishes with OK, even after unsuccessful tool use. This deliberately shows why a checker must examine the tool result. It says nothing about how often models claim success. The two direct-tool cases test a hypothesis prompted by [Codex #31748](https://github.com/openai/codex/issues/31748). The alleged version-specific difference did not reproduce with the response held fixed.

## Recheck real message handling

Use Python 3.12 and pydantic 2.13.4. Four upstream source files are required, with their original bytes. The following commands make network requests to public GitHub source files. You can also copy them from local checkouts. Neither SGLang nor a GPU is required.

~~~sh
set -eu
for tag in v0.5.16 v0.5.23; do
  mkdir -p "upstream/$tag"
  for file in protocol.py serving_responses.py; do
    curl -fsSL "https://raw.githubusercontent.com/sgl-project/sglang/$tag/python/sglang/srt/entrypoints/openai/$file" -o "upstream/$tag/$file"
  done
done
python3 check_adapter.py upstream observations.jsonl > replayed.csv
cmp adapters.csv replayed.csv
python3 controls.py upstream > rechecked.csv
cmp controls.csv rechecked.csv
~~~

The source digests in check_adapter.py match the original [SGLang](https://github.com/sgl-project/sglang) release files, copyright SGLang Team, Apache 2.0. The script verifies the four SHA-256 values before executing selected slices from each release. It imports Python typing and Pydantic symbols, supplies a minimal enclosing class for the conversion methods, then applies the corresponding ChatCompletionMessageParam union with a Pydantic TypeAdapter. See the line ranges in VERSIONS. Only the function_call_output branch for text is evaluated. The test selects the type, call_id and output fields from the synthetic result. It checks the call ID and marker, without requiring identical formatting.

The client runs and the schema replay are separate stages. We did not launch SGLang, test a model server end to end, infer any live provider's status or reproduce a specific customer's entire session. Different layers of a deployment could reject or translate the data before this boundary. The format experiment also tries text_array as a diagnostic for the internal representation. It is not advice to change a public API. No code in the kit rewrites live requests.

## Optional regeneration with real CLI binaries

Use a disposable, isolated Linux x86-64 environment with Python 3.12, zstandard 0.25.0, and trusted Codex binaries. The local server uses localhost. The test strips credentials from the client environment. A network-isolated environment with loopback available is preferable. The included source has no paid inference step. Some releases warn about fallback model metadata or helper aliases in temporary directories. Inspect the verbose output if the advertised tools differ.

The high-value two-version comparison only needs 0.150.0 and 0.151.0. To obtain all 14 from npm, allow roughly 7 GB including archives and more for the npm cache. The following optional setup downloads public packages and checks the exact archives used here before extraction.

~~~sh
set -eu
while read -r digest filename; do
  version=${filename#openai-codex-}
  version=${version%-linux-x64.tgz}
  mkdir -p "clients/$version"
  (
    cd "clients/$version"
    npm pack "@openai/codex@$version-linux-x64" --ignore-scripts --silent
    printf '%s  %s\n' "$digest" "$filename" | sha256sum -c -
    tar -xzf "$filename"
  )
done < packages.sha256
python3 run_matrix.py clients fresh.jsonl
python3 check_adapter.py upstream fresh.jsonl > fresh.csv
cmp adapters.csv fresh.csv
~~~

For a smaller run, place only the two unpacked clients in the same folder structure and use the following commands.

~~~sh
python3 replay.py --cli clients/0.150.0/package/vendor/*/bin/codex --cli clients/0.151.0/package/vendor/*/bin/codex --cases text mcp_split --runs 3 > pair.jsonl
python3 check_adapter.py upstream pair.jsonl
~~~

Timing strings and CLI metadata can vary. Compare the summary and actual marker rather than raw file hashes across new runs. This pilot does not identify a minimum safe version for any deployment. Upstream binaries, packages and SGLang code are not redistributed.
