# Agent CLI / skill verification — 2026-11-24

Intent: give an installed agent one discoverable `study-keys --skill` entrypoint plus real, schema-validated operations, without a checkout or MCP client registration. All operations reuse the existing stdio MCP server → private Unix socket → native host → extension service/repository path. There is no second annotation store.

At this November 24 checkpoint, implementation was an uncommitted working diff based on `8dd1ccf`. No commit, push, marketplace upload or publishing configuration change was performed for this task.

## Shipped and installed

- `native/cli.py`: structured command output, explicit URL/browser targeting, offline discovery, schema validation, bounded input, errors/status codes, idempotent MCP mutations and exclusive PNG output.
- `native/install_cli.py`: atomic executable Python zipapp installer, preserving the embedded manual independently of checkout location.
- `build.mjs` includes the CLI/source in the companion ZIP (Unix executable permissions retained); `native/install.py` installs the CLI alongside the existing companion.
- Installed `/Users/sidharthpadhee/.local/bin/study-keys`; refreshed `/Users/sidharthpadhee/.codex/skills/study-keys` with prior versions preserved in Codex skill-backups. The skill no longer requires a registered MCP client: CLI and MCP are alternatives.
- At this checkpoint, source, installed CLI export, installed Codex skill and companion-packaged CLI export were byte-identical. Historical SHA256: `5020afcd802b91144aee3240b00e2b3f3a6e78f0b3a0161b84e00a34c750582a`.

## Automated checks

- `npm test`: **138 passed**.
- `npm run test:native`: **49 passed**, including nine CLI tests.
- `npm run package`: passed, including packaged MV3 remote-code audit.
- Skill Creator `quick_validate.py`: **Skill is valid**, run with ephemeral `uv --with pyyaml` because PyYAML is not a product dependency.
- Setup-free packaged executable was copied from the companion ZIP to a scratch directory and executed with a nonexistent HOME outside the checkout. `--skill` succeeded and created no home/library directory. Tool/schema discovery is also tested in this environment.
- Real wire regression extends `tests/agent-wire.test.mjs`: installed CLI → real MCP process → real private socket/native framing → shared extension agent service/repository → real atomic disk store. Only browser DOM is mocked. Existing manual note/shape survive, five layers persist, identical request replay deduplicates, scoped undo restores the manual content.
- Fake-launcher regressions cover malformed reply/result/content/status shapes (including the independently reported `result:[]` case), structured errors without traceback, conflicts, offline setup, duplicate keys, unknown input, large bidirectional traffic, image overwrite refusal, full companion installation preserving existing reading data and the literal shipped example generator.

## Installed Chrome fixture

The user approved temporary AI access through the coordinating session. Initial UI showed AI access off; enabled it for this test only.

Exact disposable URL: `file:///tmp/study-keys-cli-live-20261124/fixture.html`. No unrelated page content was read. The installed CLI:

1. Diagnosed the real companion/browser connection and used its returned bridge ID.
2. Read the exact fixture and its collapsed-section coverage; initially zero annotations.
3. Executed the skill's shipped JSON generator, adapted its note to the fixture, created one grounded highlight, and replayed the identical request without duplication.
4. Added a page note, revealed the observed `details-0`, and read the now-visible source example.
5. Saved all five learning layers including an editable Producer → Queue → Worker diagram; read back **2 annotations, 5 frames**.
6. Rendered through `render_notebook --image`; inspected [the exported PNG](cli-notebook-verification.png). All five frames and arrows are readable without overlaps or clipping. Coordinator independently inspected the same image.
7. Undid only the three fixture runs, in reverse order, through `undo_study_run`. Final read-back: **0 annotations, 0 drawing elements**. Closed only the disposable document. Empty test-page metadata and undone receipts remain as the normal audit trail; no user notes were deleted.
8. Restored the AI access checkbox to **off**, observed `Value: 0` and “Enable AI access below” in Chrome. CLI status then returned `browser_disconnected`, exit 3. No user action is required to finish this implementation. Future live use requires deliberately enabling AI access again.

Raw fixture requests/responses and undo receipts: `/tmp/study-keys-cli-live-20261124/`. These contain only disposable test content.

## Discovered defects and limits

- Fixed a CLI pipe stall exposed by the larger drawing request. Requests/responses now spool to private temporary files with timeout and output bounds; uncertain writes retain their original request ID. The original stalled drawing had no receipt; its identical retry succeeded.
- Fixed an existing `cleanLayout(null)` crash that prevented the first notebook opening/rendering when no layout had been saved. Added a focused regression. Backed up the installed unpacked extension to `~/.local/share/study-keys/backup-before-cli-20261124T021546`, updated its generated content/background/drawing code and reloaded for the live check. Its manifest file remains unchanged at 1.7.4. Chrome's API reported 1.7.4 before reload and 1.7.1 afterward despite the same unpacked source path and disk manifest; this version-report discrepancy was observed, not resolved or hidden. The new notebook behavior was directly verified.
- Browser IDs are ephemeral; the bridge selects matching URL tabs, preferring an active matching tab. No new tab enumeration/tab-ID targeting, arbitrary evaluation, document review-thread API or source-document edits are claimed.
- Offline discovery works without browser setup; live operations require Python 3.11+, the companion and Chrome AI access. No new cloud credentials, servers or generation services.
- Independent read-only review from coordinator t35 found one malformed-response issue and a weakened five-layer phrase; both were corrected and verified. No additional agents were started.

## Subsequent release preparation — 2026-12-02

The checks and browser evidence above describe the November 24 checkpoint, not the final 1.8.0 package. Skill text has since gained diagram and recall guidance. Final package hashes, checks and live-test limits are recorded in [1.8.0 verification](release-1.8.0-verification.md). The user later explicitly requested keeping AI access on; the temporary off restoration above is historical.
