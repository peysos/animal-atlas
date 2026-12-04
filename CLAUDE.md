# Animal Atlas

Two synced HTML charts showing an evolutionary tree of animal life, with shared entry-content.js and entry-editor.js assets. No build step.

**Read [HANDOFF.md](HANDOFF.md) before changing anything.** It has the data format, rebuild pipeline, color system, verification snippets and known pitfalls.

The user is new to Claude Code, so explain things in plain language.

## Files
- `full-animal-tree.html`: D3 site at `http://localhost:8080/full`. **Source of truth for all data.**
- `animal-evolution-tree.html`: card site at `http://localhost:8080/`. Its `D` array is generated, so never hand-edit it.
- `tools\`: build and server scripts. `tools\serve-animal-atlas.ps1` runs the 8080 server.
- `flashcards.html` + `flashcards-data.js`: the Extinct Flashcards page (gear menu → 🃏 Flashcards on both charts). After adding or changing extinct taxa, run `tools\build-flashcards.ps1` and write a real bio for any card it lists as needing one (pass `-BiosJson`). Card images use the same browser storage as the entry editor; see HANDOFF.
- `twenty-questions.html` + `twenty-questions-data.js`: the 20 Questions game (gear menu → ❓ 20 Questions). After any tree change, run `tools\build-twenty-questions.ps1`. Extra accepted common names live in `tools\common-names.json`; keep them in `alias{}` too. Every genus also needs one line in `tools\traits-*.txt` (habitat, flight, diet, legs, beak, weight, dates, venom, eggs; format in HANDOFF); the builder lists any that are missing.
- `gallery.html`: every picture on one page (gear menu → 🖼️ Gallery). Published pictures live in `entry-images\` and are listed in `entry-content.js`; publish a new backup with `tools\publish-backup.ps1 -Backup <file>`.

## Rules
1. **Never remove taxa** without explicit consent. Every node keeps a parent, and LUCA is the only root.
2. **Change data only in `S` in `full-animal-tree.html`**, then run the rebuild pipeline (HANDOFF §4).
3. **Follow [VERSIONING.md](VERSIONING.md)** (new user rule, 2026-11-12): bump +0.1 after five separate single-entry addition requests, or exactly once for a batch request. Supporting family/order nodes are not extra requested animals. Already-present entries and non-addition edits do not count. Explicit version requests take precedence. Update the persistent counter after every completed addition.
4. **Log every change in the changelog in both files:** a note in the current version's section, or a new section when the user asks for a new version.
5. **Keep both sites in full parity:** same taxa, titles, subtitles and ranks (the rebuild `$overrides` are intentional). Keep `alias{}` in sync too.
6. **After every change, verify both live pages** (HANDOFF §8): no console errors, 1187 cards / 1186 links, 0 overlaps, 0 lines crossing unrelated cards, one root, full title parity. The taxa count changes only if the user adds taxa.
7. **Ask before adding taxa,** because the user may want to specify placement.
8. **Avoid repetitive single-child chains** such as class > family > genus where each level has only one child (user preference since v4.1): connect the class straight to the genus instead. Exception: on 2026-11-12 the user requested missing families and orders; include verified ranks for that task even when a step has only one child.

The user explicitly authorized removing repetitive genus boxes across the chart on 2026-11-14. The 50 removed boxes are documented in docs/combined-entries-v6.0.md. Preserve their family search aliases and entry-groups.js mappings so existing genus notes/images remain accessible without renaming or deleting storage records. On 2026-11-26 (v6.3) the user asked for four of them to be separate boxes again: Aepyornis, Dinornis, Mammut and Chaeropus are back inside their families (Dinornithidae and Chaeropodidae are deliberate single-genus families); keep them, and keep their entry-groups.js mappings. On 2026-12-01 (v7.0) Gavialis was restored the same way inside Gavialidae, beside Tomistoma. On 2026-11-30 (v6.7) the user approved merging Megalania into Varanus (it is Varanus priscus): entry-groups.js maps Varanus to the Megalania record and the Varanus alias holds megalania, so keep both. On 2026-12-01 Ramapithecus was renamed Sivapithecus the same way (entry-groups.js maps Sivapithecus to the Ramapithecus record; the Sivapithecus alias holds ramapithecus).

## User-authored entry content
The test editor saves text/images only in the current browser’s IndexedDB, not GitHub. Keep both views connected to the shared editor. Before switching to read-only mode or removing any editing controls, obtain and preserve the user’s latest exported backup, publish the content, and verify it. Never clear user browser storage or publish test fixtures. See docs/entry-editor.md.

## Git
The repository is on GitHub as `peysos/animal-atlas` (remote `origin`, branch `main`), published with GitHub Pages at https://peysos.github.io/animal-atlas/ (user request, 2026-11-11). The user gave standing authorization on 2026-11-12 to publish future verified project changes to GitHub and the live site. After making a requested change, verify both charts, commit the intended files, publish to origin/main, and check the GitHub Pages deployment. Do not ask for publication permission again for these requested changes; report any actual access or deployment failure. Check the remote head first and integrate concurrent changes without overwriting them; never force-push main. Commits use the private GitHub address `324647968+peysos@users.noreply.github.com` (set in this repo's git config) so the user's real email stays private; keep it that way.
- When VERSIONING.md calls for a new version, or the user explicitly requests one, and verification passes, commit it as `vX.Y: short summary` and tag it `vX.Y`.
- Every other change keeps the current version: make a normal commit and move the tag with `git tag -f vX.Y`.
- Don't restore old versions or discard changes without asking.

## Keep the docs current
When versions, counts, rules or pipeline steps change, update `HANDOFF.md`.
