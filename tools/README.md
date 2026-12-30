# tools

Generators for the study hub. They write finished HTML into the repo root, which GitHub Pages serves.

```
python3 tools/build_hub.py      # index.html (hub)
python3 tools/build_notes.py    # cmt322/index.html
python3 tools/build_cst435.py   # cst435/index.html
python3 tools/build_cmt323.py   # cmt323/index.html
python3 tools/build_cse341.py   # cse341/index.html
python3 tools/build_cat402.py   # cat402/index.html
python3 tools/build_cpc357.py   # cpc357/index.html
python3 tools/build_cat405.py   # cat405/index.html
python3 tools/build_cse342.py   # cse342/index.html
python3 tools/build_cse441.py   # cse441/index.html
```

Python 3 only, no packages needed.

| File | Used by | Purpose |
|---|---|---|
| `build_hub.py` | hub | Hub page: its own CSS and JS are inside the script |
| `build_notes.py` | CMT322 | CMT322 notes page, Weeks 1 to 5, 9 and 10 (contains its own content and mind-map helper) |
| `build_cst435.py` | CST435 | CST435 notes page: Topics 1 to 5, Big picture, cheat sheet, flashcards |
| `cst435_more.py` | CST435 | Topics 6 to 11: mind maps, visuals, terms, boss fights |
| `cst435_engage.py` | CST435 | Quick checks, scenarios and mock tests for all 11 topics (localStorage key `storymode-cst435-v1`) |
| `extra_cst435.css` | CST435 | CST435-only styles for Topics 6 to 11 (colours w9 to w11, process, VM/container stacks, schedules) |
| `build_cmt323.py` | CMT323 | CMT323 notes page (Weeks 1 to 3) with its own small SVG helpers |
| `build_cpc357.py` | CPC357 | CPC357 notes page (Topics 1 to 8, Project). Same helpers and CSS as CAT402. Topics 4 to 6 content in `cpc357_more.py`, Topics 7 and 8 in `cpc357_data.py`; engagement content in `cpc357_engage.py` (key `storymode-cpc357-v1`) |
| `build_cat405.py` | CAT405 | CAT405 notes page on the owner's MyMakanRoute project (Topics 1 to 6, Status, Meeting). No slides; same helpers and CSS as CSE341 |
| `build_cat402.py` | CAT402 | CAT402 notes page (Topics 1 to 8, Mini project, Exclusive Tips). Same helpers and CSS as CSE341. Topics 6 to 8 content in `cat402_more.py`; engagement content in `cat402_engage.py` (key `storymode-cat402-v1`); `extra_cat402.css` lays the 8-topic chain out four per row |
| `build_cse341.py` | CSE341 | CSE341 notes page (Topics 1 to 5). Copies the SVG helpers from `build_cmt323.py` and uses `extra_cmt323.css` for diagrams |
| `notes_lib.py` | CST435 and others | Shared helpers: `mindmap`, `terms`, `psn`, `qa`, `week` (optional `mid` and `end` slots for engagement blocks) |
| `style.css` | all notes pages | Notebook look, topic colours, mind maps, flashcards |
| `extra_cmt323.css` | CMT323 | Redrawn-diagram styles, 3-step chain, time/space grid, value-chain grid |
| `extra_cst.css` | CST435, CMT323 | Timelines, bars, layers, Flynn grid, calculator and similar components |
| `bigp.css` | all notes pages | The "Big picture" section at the top of each page |
| `script.js` | all notes pages | Flashcards flip and the image lightbox |
| `cmt322_engage.py` | CMT322 | Quick-check, scenario and mock-test content |
| `engage_lib.py` | CMT322, CST435 | Shared markup for quick checks, scenarios, mock tests, done buttons, flashcard "I know this" and the progress bar |
| `engage.js`, `engage.css` | CMT322, CST435 | Behaviour and look of the quizzes, scenarios, mock tests, mark-as-done and progress bar (localStorage) |

Running a builder rewrites its page completely, so never hand-edit the generated HTML. See `CLAUDE.md` in the repo root for the rules and the checklist before pushing.

CSE342 files: `build_cse342.py` builds `cse342/index.html` (Topics 1 to 3, same SVG helpers as CSE341, CSS `style.css` + `extra_cst.css` + `bigp.css` + `extra_cmt323.css` + `engage.css`). `cse342_engage.py` holds its quick checks, scenarios and mock tests (localStorage key `storymode-cse342-v1`) and uses `engage_lib.py` for the markup. `engage_lib.py` is the shared engagement markup (same file as in the CST435 change).

CSE441 files: `build_cse441.py` builds `cse441/index.html` (Topic 5 in Parts 1 to 5, same helpers and CSS as CSE342). `cse441_engage.py` holds its quick checks, scenarios and mock tests (localStorage key `storymode-cse441-v1`).
