# Design of overview.html (the page for selecting projects)

Built by `python3 build_overview.py` (run in `thesis_search/`) from `data/` (or the invented `examples/*.example.csv` while `data/` is empty) and `overview_template.html`. Never edit `overview.html` or `examples/overview.example.html` by hand; change the template or data and rebuild. Test script changes with a stub DOM under bun (no browser is available in the sandbox) and say so when reporting.

This file describes the page as it is now. 

## Words
- The page says **lab** for a research group or company. The data uses the same word (`labs.csv`, `lab_id`). IDs stay `G01`, `G02`, ... .
- **Match** is Claude's preliminary 1-5 estimate (`match_preliminary`); **Status** is your own judgement.
- Statuses: undecided (`new` for projects, empty for labs), very, medium, maybe interested, rejected. Colours: gray, green, yellow, orange, red.

## Layout
- Header: title, theme button (auto, light, dark), `?` help.
- Top boxes: two rings (decided; shortlist) and status chips on the left, notifications (deadlines) on the right. Chips and ring segments toggle statuses in the filter; several can be selected.
- Sticky bar: search, **Group by lab / All projects in one list**, **Filters** (active filters listed underneath, right-aligned, with Clear all).
- Sticky column header: Title, Field, Lab, Match, Status. Each is a button box: name and arrow sort, funnel filters (no funnel on Title).
- Floating **↑** (back to top, hidden at the top) and **Next** buttons and unsaved-changes badge bottom right.
- **Open all / Close all** button on the first section heading of the list.

## Rows
- Project rows and **Lab info** rows share the same markup and style. Lab info shows `Own topic: ✓ / ? / ✗` after the name and the lab's most common field.
- Grouped by lab: the lab line is plain text with a triangle; Lab info is the first row inside. One list: lab info rows are sorted among the projects.
- Open card: field names on the left, entries aligned on the right; empty fields keep an empty row. Judgement is a large status pill; **Reject whole lab** rejects only undecided projects (reason "Lab rejected") and the lab if it has no status.

## Behaviour
- Defaults: theme auto, grouped by lab, sorted by match (highest first), no filters, all closed.
- Remembered in the browser: theme, view, sort, filters and search, unsaved decisions.
- Nothing opens by itself; only `n` / Next opens the next undecided item.
- Status can be set from a row (including back to Undecided). Clear all removes filters and search only.
- Filters panel: only labs, own topic possible, has a deadline or start date.
- Decisions stay in the browser until pasted to Claude (`c` copies). A warning appears at every 10 unsaved changes; leaving is blocked only if saving to the browser fails.
- Hovering a control shows an explanation (drawn by the page; hidden while a menu is open).

## Apply checklist and missing data
- Lab info and every project card show **Apply checklist** (from the lab's `apply_checklist`) with **Copy checklist** (Markdown task list, optional items marked).
- A dashed **no data** mark on a row means something important is missing: summary, contact, what to submit, an unseen form, no projects, unreadable pages. The open card has a **Missing data** box listing each gap and how to get it.
- `n` / Next: if nothing undecided is in the current view, it goes to the next visible row.

## Keyboard
`n` next, `p` previous, `1` very, `2` medium, `3` maybe, `0` reject, `i` more info, `l` open link, `c` copy decisions, `o` open or close all, `h` or `?` help, `/` or Ctrl+K / ⌘K search (Enter leaves and keeps it; Esc clears, then leaves).

## More filters
- Semester project (possible / unclear / thesis only), Where (research labs / companies; a company is a lab whose institute starts with "Company"), Has my comment (the automatic "Lab rejected" alone does not count).

## Changing the page
- Edit `overview_template.html`, rebuild, and say plainly if a change was not seen in a browser.
