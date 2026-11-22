# physics.colbois.ch

Research website of Jeanne Colbois, built with [Jekyll](https://jekyllrb.com/) and
hosted on GitHub Pages. It reproduces the style of the original Odoo site.

**Updated automatically:**

- **Publications:** fetched from arXiv every night, with the journal versions found on Crossref.
- **News about new preprints and publications** appears on the homepage.
- **Highlights:** each year's journal papers are added to "Highlights &lt;year&gt;".
- **Upcoming events:** talks in the future are marked "upcoming" and move to the past by themselves.

**Edited by hand:** everything else, in plain text files (see below).

## Where to edit what

| To change... | Edit |
|---|---|
| Talks (Talks page + homepage events) | `_data/talks.yml` |
| Homepage news (workshops, organizing, ...) | `_data/news.yml` |
| Homepage personal highlights | `_data/highlights.yml` |
| Publication tweaks (hide a paper, add links/visual abstracts, badge, custom news text, thesis) | `_data/publications_manual.yml` |
| Homepage introduction | `index.html` |
| Research, People, Join us, Contact | `research.md`, `people.md`, `workwithme.md`, `contactus.md` (Markdown) |
| Resources sections (one page each) | `resources/*.md`; overview in `resources.md`, shared introduction in `_includes/resources-intro.html` |
| Add a Resources section | create `resources/<name>.md` (copy an existing one) and add it under Resources in `_data/navigation.yml` |
| Menu | `_data/navigation.yml` |
| Colors, fonts, layout | `assets/css/main.css` |
| Images and files | `assets/images/`, `assets/files/` |

Each data file starts with a short explanation of its fields. Two rules:

- Write dates **in quotes**: `date: "2026-05"` (or `"2026-05-14"`, or `"2026"` if unknown).
- **Never edit** `_data/publications.yml` or `_data/news_auto.yml`: they are overwritten by the script.

Example, adding a talk at the top of `_data/talks.yml`:

```yaml
- date: "2027-03"
  event: APS March Meeting
  location: Denver, USA
  type: Invited
  title: My talk title
```

## Working locally

First time only:

```bash
make install        # installs Jekyll into ./vendor (needs ruby-dev)
```

Then:

```bash
make serve          # preview at http://localhost:4000, reloads when you save
make test           # checks the data files for typos (run before pushing)
make update         # fetch new publications now (otherwise GitHub does it nightly)
make help           # list all commands
```

After editing, commit and push:

```bash
git pull            # get the nightly publication updates first
git add -A
git commit -m "Add talk at APS March Meeting"
git push            # GitHub rebuilds and publishes the site in ~1 minute
```

## How the automatic part works

`scripts/update_publications.py`:

1. Queries the arXiv API (`au:Colbois`) and keeps papers by "Jeanne Colbois" / "J. Colbois".
2. For each paper, gets the journal version from Crossref: via the DOI recorded on arXiv, or else by searching Crossref for the same title with a Colbois author.
3. Applies `_data/publications_manual.yml` (exclusions, links, ...), numbers the journal articles in
   order of arXiv submission, and writes `_data/publications.yml` and `_data/news_auto.yml`.
4. Keeps the raw metadata in `scripts/cache/` so it also runs offline (`--offline`).

The GitHub Actions workflow (`.github/workflows/deploy.yml`) runs on every push and every night:
tests, then the script, commits the updated data if anything changed, then builds and deploys the site.

If a paper is matched wrongly or not found, set its DOI by hand in
`_data/publications_manual.yml` (`overrides` → `doi:`), or hide it (`exclude`).

## Publishing on GitHub Pages (one time)

1. Create an **empty** repository on github.com (no README), e.g. `website`.
2. Push this repository:
   ```bash
   git remote add origin git@github.com:<your-user>/website.git
   git push -u origin main
   ```
3. On GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
4. Open the **Actions** tab and run "Update and deploy" (or push any change).
   The site appears at `https://<your-user>.github.io/website/`.
5. Custom domain: **Settings → Pages → Custom domain** = `physics.colbois.ch`, then at your
   DNS provider create a `CNAME` record `physics` → `<your-user>.github.io`.
   (Keep the Odoo site until the GitHub version is checked.)

Note: links written as `/talks` or `/assets/...` inside the data files assume the site is served at the
root of a domain (as with `physics.colbois.ch`). On a `github.io/website/` preview address those few
links lead to the wrong place; the menu and pages themselves work everywhere.
