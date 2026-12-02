# Animal Atlas

An interactive evolutionary tree of animal life: over 900 living and extinct animals and groups, from sponges and trilobites to whales, dinosaurs and birds, showing how they are all related.

**Live site:** https://peysos.github.io/animal-atlas/

- **Card view** ([animal-evolution-tree.html](animal-evolution-tree.html)): rank-colored cards you can pan, zoom and search.
- **Full tree** ([full-animal-tree.html](full-animal-tree.html), also at `/full/`): the same tree drawn with D3.

Features include search by scientific or common name, a scrolling bar of every order and family, highlight filters (by rank, extinct only, living only, key evolutionary steps), several themes including Fossil and T. rex, full phone support (pinch to zoom), and **Extinct Flashcards** ([flashcards.html](flashcards.html), from the gear menu): 169 flip cards, one for every extinct genus, sorted into groups (dinosaurs, mammals, pterosaurs and more), each with a short bio, a Copy name button and a spot for your own picture.

Both pages are plain HTML files with shared entry-editor assets and no build step. `full-animal-tree.html` holds the data; `HANDOFF.md` explains the data format and the rebuild pipeline in `tools/`.

## Write your own entry information

Select an entry (white glow), then click or tap it again to open the test editor, write text, add images and captions, then Save. Work is stored only in your current browser; it is not automatically published. Download a backup regularly so it can be restored or used to publish the finished content. [Editor guide](docs/entry-editor.md).

The **Gallery** (gear menu → 🖼️ Gallery) shows every published picture on one page, with names and captions.

**20 Questions** (gear menu → ❓ 20 Questions) is a guessing game: the Atlas picks a secret genus and you ask up to 20 yes-or-no questions about its groups, then guess it by scientific or common name. Rounds cost tokens, wins pay them back, and tokens refill over time.
