# Study Keys 1.8.0 release candidate — 2026-12-02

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
The installed CLI reports companion 1.8.0 and the existing Chrome bridge 1.7.4.
The Chrome extension candidate has not yet been activated.

## Outstanding Chrome gate and delivery state

Computer Use fails before any UI operation: **Sky Computer Use native pipe
startup failed** and **browser access host is unavailable**. Retrying app access
and resetting/re-inventorying Computer Use still returned no usable surfaces.
The user has been asked to reconnect it. No unrelated tab was accessed or
reloaded, no browser setting changed, and no live keyboard result is claimed.

Required fresh Chrome checks once control is restored: activate the candidate;
open a disposable local media fixture; press . to play and again to pause; hold
it to check one toggle; type . in website fields and Insert mode; verify the
legacy Space p p path and visible no-player error; verify the guide and notebook
opening. Use the CLI only on the disposable fixture for read/save/render/undo.

The release candidate is built and locally checked. **Not yet pushed, uploaded,
submitted or published.** Main is still based on 8dd1ccf, fetched December 2.
The latest pre-release scheduled workflow (46812024609) reported
**Chrome Web Store 1.7.4.36: published**. This is evidence for the old release,
not delivery of 1.8.0. Main push is held pending the requested fresh Chrome test.
