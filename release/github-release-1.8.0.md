Study Keys 1.8.0 adds an installable agent CLI, richer visual learning, and plain-period playback control.

- Press **.** in Normal mode to play or pause the current tab’s video or audio. Holding it does not repeatedly toggle playback. Editors and Insert mode keep normal typing; **Space p p** also works.
- Run **study-keys --skill** for the complete self-contained agent guide. Offline help/schema discovery works without Chrome or a checkout. Live commands reuse the existing companion and annotation/notebook store, with explicit URL targeting, revision protection and safe retries.
- Full studies save five learning layers, useful numbered diagrams, closed-book recall prompts, a changed case, separate answers and delayed-review suggestions in the existing notebook and page notes.
- The companion ZIP includes the optional standalone Learn by Layers skill: **python3 install_skill.py --skill learn-by-layers**. Study Keys does not depend on it.
- First notebooks open correctly when no layout has been saved. The lockfile updates cross-spawn to a patched compatible version.

Update the local companion from this release to install the CLI and current native components. Add **~/.local/bin** to PATH, reload the extension and refresh safe-to-reload reading tabs. Existing notes, drawings, registration IDs and client settings are preserved. No new Chrome permissions are added.

Verified with 139 JavaScript tests, 50 native tests, a production package/MV3 audit, and live installed-Chrome playback/typing/notebook plus CLI save/render/undo checks. The local extension and companion both report 1.8.0. Details: **release/release-1.8.0-verification.md**. A GitHub package, Web Store submission and Google approval are separate delivery states.
