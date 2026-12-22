# Thesis search

Find a research project at university: a master's or bachelor's thesis, or a **semester project**. Claude collects labs and projects, you judge them on a local web page, and later Claude helps you write to the supervisors.

It is separate from the job workflow and does not touch the job tracker.

## Try it with the invented examples

Open `thesis_search/examples/overview.example.html` in your browser; nothing to install or build. All labs, people and addresses in it are made up.

Your own page is `thesis_search/overview.html`, built by `python3 thesis_search/build_overview.py` from your data.

## Use it

1. Run `/setup` once if you have not, so your profile is in `CLAUDE.md`.
2. Run `/thesis-search`. The first time it asks about your university and interests.
3. Judge projects on the page: `n` next, `1` very, `2` medium, `3` maybe, `0` reject.
4. Press `c`, then paste the lines after `/thesis-search` to save them.
5. Run `/thesis-search` again any time: to search for more, add a link, or read pages you saved into `thesis_search/postings/`.

## Files

| File | What it is |
|---|---|
| `PROCESS.md` | The procedure Claude follows |
| `evaluation.md`, `motivation_email.md` | How projects are assessed and emails are written |
| `examples/*.example.*` | Invented data, a ready-made example page, and an example university setup (ETH Zürich); copy a data or setup file and drop `.example` |
| `setup.md` | Your university's rules and your preferences (created on first run) |
| `data/labs.csv`, `data/projects.csv` | Your search; the source of truth |
| `postings/`, `sources/`, `labs/` | Saved pages and notes |
| `overview_template.html`, `build_overview.py`, `set_status.py` | The page and its scripts |

Everything about your own search is ignored by git (see `.gitignore` here).
