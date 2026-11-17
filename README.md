# SEM5 — BCA Semester V study notes

Offline, self-contained HTML notes for the BCA 5th semester (Data Science) theory papers at
J.C. Bose University. Every file works from a double-click, on a phone too: no server, no network,
no build step to read them.

**Start here: [`sessional/index.html`](sessional/index.html)**

## The four papers

| Subject | Code | Predicted Qs | Full notes (Units I–IV) | Quick revision |
|---|---|---|---|---|
| Java Programming | BCG-301-V | `java-predicted.html` | `java-full-notes.html` | `java-full-revision.html` |
| Data Acquisition, Analysis & Visualization | BCD-301-V | `daav-predicted.html` | `daav-full-notes.html` | `daav-full-revision.html` |
| Speech and Audio Processing | EEU-322-V | `speech-predicted.html` | `speech-full-notes.html` | `speech-full-revision.html` |
| Machine Learning-1 | BCG-321-V | `ml-predicted.html` | `ml-full-notes.html` | `ml-full-revision.html` |

All of them live in `sessional/`. The September sessional files (`*-sessional-u1-u2.html`,
`*-revision.html`, `*-important.html`, Units I–II only) are still there, linked from the bottom of
the index.

### What each layer is

- **Predicted Qs** — past papers read question by question, then a frequency table, a predicted
  paper, and 16 questions written out at full 15-mark length, ranked *Very likely / Likely /
  Syllabus gap*, plus a 25–30 pair bank for the 1.5-mark Question 1. The weighting is derived from
  the papers listed in each file's evidence table, not guessed.
- **Full notes** — every syllabus topic: plain-English hook, exam-writable definition, a diagram you
  can redraw by hand, points, comparison tables, worked numericals (every number computed, not
  typed), mnemonics, "common mistake" notes where the class notes were wrong, a short-answer bank
  and long-answer frames.
- **Quick revision** — generated from the same source: definitions, figures, tables, mnemonics,
  short answers and long-answer frames only.

Java: every program in the notes was compiled and run, and the printed output is the real output.

### Markdown copies, for AI agents

`sessional/md/` holds a Markdown version of all twelve pages (maths as `$…$`, code fenced, each
figure as its caption plus its labels). Paste one into an assistant when you want it to quiz you or
explain a topic. Regenerate with `python sessional/_build/to_md.py` after any rebuild; never hand-edit.

## Building

Source lives in `sessional/_build/`: `frag/*.html` fragments, one per unit, with the end-sem units
assembled from `parts/` and the predicted pages from `parts-pred/`. Never edit the output HTML —
edit a fragment and rebuild.

```text
cd sessional/_build/katex && npm install            # KaTeX, once (maths is rendered at build time)
python sessional/_build/build.py [ml speech java daav]
python sessional/_build/assemble_endsem.py <key> <3|4> --write   # re-assemble a unit from parts/
python sessional/_build/check_pred.py <key> <A|B>   # check one predicted part file
python sessional/_build/check_java.py               # compiles + runs every Java program (set JDK_BIN)
python sessional/_build/probe.py [--full|--pred] <key>           # headless-Chrome layout probe
python sessional/_build/to_md.py                    # refresh sessional/md/
```

Python 3.11+ with `numpy` and `pymupdf`; Node 18+; a JDK 17+ for the Java checker.

`.github/workflows/pages.yml` publishes `sessional/` to GitHub Pages on a push to `main`.

## What is not in here, and why

- **Class notes, lecture slides, textbooks and past-paper scans** (`*.pdf`) — they belong to the
  teachers, the university and the publishers. The notes were written *from* them; the sources
  themselves are not republished.
- **NPTEL Software Engineering material** (`SE/`) — lecture transcripts and official assignment
  answer keys from Prof. Rajib Mall's course (IIT Kharagpur, noc26_cs151). Not mine to publish.

Past-paper **questions** are quoted in the predicted files, with the paper and year named, so the
prediction can be checked against its evidence.

## Use

These are one student's study notes, shared in case they help someone sitting the same papers.
They are not official university material and carry no guarantee: a predicted question is a
prediction, and a "common mistake" note is one reader's correction. Check anything that matters
against your own syllabus and teacher. Corrections are welcome.

`CLAUDE.md` is the maintainer handoff: build contracts, rules, and the list of mistakes found in the
class notes.
