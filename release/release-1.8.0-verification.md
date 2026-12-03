# Study Keys 1.8.0 verification — 2026-12-03

## Intent and scope

Finish the existing uncommitted CLI and learning-skill work, fix first-notebook
opening, add the user-requested **plain period (.)** play/pause shortcut, test the
candidate in Chrome and release through the existing GitHub/Web Store workflow.
Preserve all reading data, manual edits, unrelated tabs and prior work. The
release is authorized by the user's request on December 2. No permission,
publishing identity or CI policy expansion is part of this release.

## Implementation

- CLI zipapp, shared MCP schemas/bridge/store, offline manual/discovery, structured
  errors, exact URL targeting, retry/receipt/undo and PNG output.
- Self-contained Study Keys guidance; optional standalone Learn by Layers.
  Both skills are included in the helper ZIP. Its explicit skill selector
  retains default Study Keys behavior and backup/rollback protection.
- Five-layer study, numbered native editable diagrams, green success/red failure
  and distinct orange caution labels, recall/transfer prompts, separate answers
  and suggested delayed review. Source grounding and preservation still apply.
- Period aliases the existing current-page media action, inherits typing/Insert,
  composition/modifier and repeat guards, and is listed in the keyboard guide.
- Null saved notebook layouts use the existing default layout.
- Source manifest/package/native component versions are 1.8.0. CI retains its
  fourth commit-count component. Existing Chrome permissions are unchanged.
- Updated transitive cross-spawn 7.0.6 → 7.1.2 after a fresh audit reported
  [GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m).
  The advisory concerns Windows batch invocation; no claim is made that the
  supported macOS/Linux runtime was affected. Other dependency pins are retained.

## Automated and artifact verification

- **139 JavaScript tests pass**, including real CLI/native wire persistence,
  idempotent replay, scoped undo, manual-content preservation and media behavior.
- **50 native tests pass**, including independent optional-skill installation,
  backup/idempotency and extracted companion installation outside the checkout.
  After the final diagnostic-text correction, all six skill-installer tests
  passed again.
- **npm run package passes**, including the final artifact MV3 remote-code audit.
- **npm audit --omit=dev: zero known vulnerabilities** after the targeted update.
- Both skills pass Skill Creator quick_validate.py using temporary PyYAML.
- Extracted actual helper ZIP into a disposable directory. Its executable CLI
  exports the exact current manual, help/tools/schema work with a nonexistent
  HOME outside the checkout, no HOME/library is created, executable bits are
  present, and both skill installers succeed. Extension ZIP source and version
  match the built candidate. No source checkout is needed for those operations.
- Manual SHA256: 5d6dd051b31593decca7b15c3a81e7b29c6ca29e4b819009da5da5492a82a9e1.
- Package SHA256 sums: [SHA256SUMS-1.8.0.txt](SHA256SUMS-1.8.0.txt).
- Local logs: /tmp/study-keys-1.8.0-{js-tests,native-tests,package}.log;
  /tmp/study-keys-1.8.0-audit.json and skill-installer-tests.log.
- No independent review agent was started under the session's delegation rule.
  Earlier independent CLI review and installed-browser fixture evidence remain
  dated historical evidence in cli-skill-verification.md, not fresh UI proof.

## Local installation and preservation

Updated the existing registered companion and ~/.local/bin/study-keys, retaining
its original allowed extension ID and no MCP/client-settings changes. Updated
the installed Study Keys skill with a backup. The installed Learn by Layers
skill is a symlink into the user's notes workspace; it already matches source
and was deliberately preserved. The installer refuses symlink destinations.
SHA256 comparison confirms all **40 existing reading-data files are unchanged**
after local installation. The companion and native-manifest backup is outside
the repository, under /tmp/study-keys-1.8.0-local-backup-20261202T093646Z.
At the December 2 preparation checkpoint, the installed CLI reported companion
1.8.0 and the Chrome bridge still reported 1.7.4. The completed installation
and live checks below supersede that checkpoint.

## Installed Chrome verification — 2026-12-03

Restarting the agent session restored native Computer Use. The separate browser
tab connector remained unavailable, so all UI actions used native Chrome controls.
No user browsing tab was reloaded or closed. Test tabs were disposable localhost
fixtures with preview-script injection explicitly disabled (`installed=1`).

- Activated the built extension under the original public key/ID. On the media
  fixture, . started playback (paused=false), a second . paused it (paused=true).
  A 1.5-second held press left it playing. Website keydown/keypress/keyup counters
  stayed zero for handled commands; no website Space/fullscreen shortcut fired.
- Typed . in First field: the original draft gained a literal period and media
  stayed paused. In Insert mode the website received period's full key cycle,
  with playback unchanged. Ctrl+C returned to Normal. Shift+period passed through
  as >. The legacy Space p p action still started playback.
- Filtered the actual in-app guide for "play": both . and Space p p appeared.
- Opened the first editable Excalidraw notebook successfully, observed local save,
  and closed it through Save and close. A page without media displayed the
  expected visible "No playable video or audio" message.
- Through the installed CLI/native/real Chrome bridge, read a fresh exact fixture
  URL, saved one grounded highlight, two separate recall/answer notes, and all
  five native learning frames (21 elements). Read-back confirmed 3 annotations
  and 5 frames. Rendered the notebook and inspected the actual PNG. Corrected
  the fixture's tight compiler edge-label placement with a scoped native patch;
  the final numbered label, arrow and neutral/green states are legible.
- Undid only the layout run and study run, in reverse order. Final read-back:
  **zero annotations, zero drawing elements**. Empty fixture metadata/undone
  receipts remain as normal audit history. All test tabs were closed.
- The first duplicate-URL test hit the expected active-edit/save guard and was
  not forced. A uniquely identified fresh fixture completed the live test.
  Final fixture URL:
  `http://127.0.0.1:8788/fixtures/focus-media.html?installed=1&release=1.8.0-cli-final`.
- Reloading the old unpacked path showed stale 1.7.1 metadata despite executing
  the new shortcut. Loading the byte-identical build from the versioned
  `~/.local/share/study-keys/chrome-1.8.0` directory resolved it. Chrome details
  now show **1.8.0**, the original **jcjililghkknjbifgcnnkipiblmmmhid** ID and
  retained site/file/incognito settings. CLI status independently reports
  companion **1.8.0** and browser extension **1.8.0**. No new permissions added.
- Hash comparison after live testing confirms all **40 pre-existing reading-data
  files are unchanged**. No user notes/highlights/drawings were removed.

[Inspected notebook PNG](1.8.0-notebook-verification.png).
Local requests/receipts: `/tmp/study-keys-1.8.0-live-*`.
The replaced unpacked folder is backed up at
`~/.local/share/study-keys/backup-before-1.8.0-20261203T060659Z`.
AI access remains on per the user's explicit preference.

## Delivery

Implementation checkpoint tested: `5a47b84` (plus its prerequisite `a47d1c9`).
The subsequent verification commit changes release evidence only. The requested
Chrome gate is complete; release is authorized through the existing main-push
workflow. GitHub publication and Google approval are distinct states. See the
[1.8.0 release](https://github.com/dragod812/study-keys/releases/tag/v1.8.0)
for publication receipts and the linked hosted workflow result.
