# Optional Markdown report

Use this for repeatable exports. The assistant gathers and interprets evidence. The Python script only checks structure, orders the actions and formats text. It cannot verify a fact, judge a source or redact private details.

1. Read the example input at `examples/mobile-repairs.json` if using the full repository. For a standalone skill installation, use the schema below instead.
2. Create a new UTF-8 JSON file. Use only redacted, single-line text. Never include a private address, customer names, access tokens or internal dashboard links. Use public URLs without tracking parameters and short access notes for unavailable evidence.
3. From the skill directory, run `python3 scripts/report.py audit.json -o report.md`. The output file must be new. Omit the output option to print to the terminal. Requires Python 3.9+ and uses only the standard library.
4. Read the result. Check evidence, links and privacy before sharing. Source labels are shown at the end of the report.

## Input fields

| Key | Contents |
| --- | --- |
| business, place, goal | Separate strings for display name, public service area and customer goal |
| date | Audit date in YYYY-MM-DD format |
| sources | Object mapping short IDs such as S1 to a dated observation, source URL or access note |
| areas | Object containing exactly Website, Google Business Profile, Local search, Reviews and Social |
| actions | Array of up to three tasks, sorted on output by Now, Next and Later |
| follow_up | A measurable next check with time period and any limitations |

Each area contains `status` (Fix, Check, Working or Not checked), `finding` and a non-empty `sources` array of IDs. Each action contains `when`, `task`, `owner`, `effort`, `verify` and a non-empty `sources` array. If an area needs a fix or a check, include at least one action. The first action after sorting becomes the lead. With no actions, the report states that no immediate change was identified.
