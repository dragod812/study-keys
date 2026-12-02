# Diagram-first skill update — 2026-11-24

Updated the self-contained Study Keys manual and created a standalone `learn-by-layers` skill. Existing CLI implementation changes in this working tree were preserved. No commits, pushes, marketplace changes, or changes to the saved JobSet study were made for this update.

## Behavior

- Pick architecture/component, sequence, state, decision, entity or class/member diagrams according to the learner's question.
- Mechanics usually includes structure plus behavior. Number actual interactions/events and reuse those numbers in the explanation. Distinguish concurrency, calls/returns, asynchronous events and ownership rather than inventing a total order.
- Carry example values/units through the trace; include failure/recovery paths, captions, interpretation and prediction/recall checks where useful.
- Several small meaningful diagrams replace arbitrary diagram-count quotas. Layout validation includes arrow direction, readable numbers and semantics, not only parsing.
- Generic skill uses Mermaid and defaults to layers 1–3 plus a depth checkpoint; explicit full requests get all five. It saves to the requested/current destination and diagnoses unavailable render/PDF tools rather than naming nonexistent scripts.
- Study Keys contains its entire workflow, with no direct reference/dependency on another skill. Full study still means all five layers in one pass in the same notebook. Its simple layer schema and native editable sequence/component/class/state layouts are described separately, with actual supported element fields and revision/undo protections.

## Verification

Both skills passed Skill Creator `quick_validate.py` (temporary uv PyYAML environment). The four source examples present at that checkpoint in `skills/learn-by-layers/references/diagram-patterns.md` rendered successfully with the repository's Mermaid version in a disposable local browser fixture: architecture with numbered interactions, success/failure sequence, lifecycle states and classes/members/cardinality. Browser output explicitly reported **4/4 diagrams rendered**. Actual screenshots were inspected for label legibility and direction; these were not parser-only checks.

A second disposable HTML fixture exercised the Study Keys guide's native sequence recipe over the installed CLI and real browser bridge. Created a native editable frame containing three participants/lifelines and four numbered messages (21 elements); exported and inspected the PNG. Requests and returns were visually distinct, labels had whitespace and messages ran top-to-bottom. Explicit null binding/committed-point fields prevent renderer normalization from invalidating scoped undo. A second run using those documented fields saved, rendered and successfully undid through `undo_study_run`. Test content was cleared and both verification tabs closed. The existing JobSet tab still showed **11 saved**. AI access remains on per the user's current preference.

Fixture artifacts: `/tmp/study-keys-sequence-check/sequence-normalized.png`, requests/receipts in the same folder; Mermaid page/build under ignored `.preview/layer-skill-check/`, status captured at `/tmp/learn-layers-mermaid-check.json`. The temporary loopback server was stopped.

`npm run test:native`: **49 passed**. `npm run package`: passed, including MV3 package audit. No additional product logic was changed here beyond clarifying the skill installer's connection message, so unrelated JavaScript tests were not repeated (the preceding implementation checkpoint recorded 138 passed).

## Installed state

- New: `~/.codex/skills/learn-by-layers`, including examples and UI metadata; matches maintained `skills/learn-by-layers` files.
- Updated: `~/.codex/skills/study-keys`; previous copy backed up outside discovery.
- Rebuilt/reinstalled: `~/.local/bin/study-keys` and companion package. Its `--skill` bytes match source and installed Codex skill; the helper ZIP carries the same Markdown.
- Historical Study Keys manual SHA256: `918fbcbb14844d516af388ff2ed954d16fe1ff7aeb06b27253574aa1eeebea08`.
- Verified exported Study Keys text contains no `learn-by-layers` reference. Offline discovery and all required website-study guidance remain within its own export; real input schemas remain discoverable through `tools` / `schema`.

## Subsequent release preparation — 2026-12-02

The current skill adds a fifth diagram example for outcome colors and recall/feedback/spacing guidance. The four-diagram browser check above does not claim to cover that later example. The optional cross-skill reference introduced afterward was removed before the 1.8.0 candidate, restoring the standalone contract. The companion now bundles both skills; `install_skill.py --skill learn-by-layers` explicitly installs the optional standalone teaching skill. Final checks and any browser limits are in [1.8.0 verification](release-1.8.0-verification.md).
