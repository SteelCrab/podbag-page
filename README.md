# podbag-page

<img src="site/favicon.png" alt="Podbag" width="64" align="right">

The website of [podbag](https://github.com/SteelCrab/podbag): [podbag.dev](https://podbag.dev).

## Contents

- [What is here](#what-is-here)
- [Build it](#build-it)
- [Edit the user guides](#edit-the-user-guides)
- [Write a blog post](#write-a-blog-post)
- [Add a Training module](#add-a-training-module)
- [Deploy it](#deploy-it)
- [License](#license)

## What is here

- `site/page.html`: the page template. `site/i18n/<lang>.json`: its text in 7 languages
  (en, ko, ja, zh-CN, fil, es, vi).
- `site/scenes.css`, `site/scenes.js`: the home page's scenes, which play when they come into view.
  `site/install.html`, `site/benchmarks.html`: the Install and Benchmarks pages.
- `site/style.css`, `site/main.js`, `site/404.html`, `site/_headers`: the rest of the site.
- `dev/docs/site.py`: builds every language into one folder.
- `site/docs/` contains user guides and localized technical references for the site's seven
  languages. The English technical reference comes from the engine repository's `docs/usage.md`.
- `site/training/`: the Training modules and their list. See [Add a Training module](#add-a-training-module).
- `site/brand/`: the logo files of `/brand/` (SVG, PNG). `dev/docs/brand.py make` draws them from
  the podbag repository's `desktop/icons/bulk-bag.png`; see the top of that file.
- `site/cloudflare.config.ts`: the Cloudflare Worker that serves the folder.

The build also takes these from the podbag repository:

- the pictures (`docs/images`) and the videos (`docs/media`),
- `install.sh`, served at `https://podbag.dev/install.sh`,
- the version (`Cargo.toml`) and the pictures' texts (`dev/docs/storage.py`).

## Build it

```sh
git clone https://github.com/SteelCrab/podbag ../podbag   # once, next to this folder
python3 dev/docs/site.py _site
python3 -m http.server -d _site 8000                     # look at it
```

- `PODBAG_REPO=/path/to/podbag` uses another clone.
- Every language must have every English string. The build stops if one is missing.

## Edit the user guides

- Edit the matching Markdown files for all seven languages in `site/docs/`.
- Keep section IDs the same across languages, for example `## Run a container {#containers}`.
- Link to pages as `/docs/cli/`, `/training/`, or `/blog/container-basics/`. The build selects
  the reader's language and keeps shared asset paths as written.
- Build the site and run `python3 dev/docs/check_links.py _site` to check guide links and section IDs.

## Write a blog post

- A post is one folder: `site/blog/posts/<slug>/`, with one Markdown file per language
  (`en.md`, `ko.md`, …). A language without its file does not list the post, so write all
  seven.
- Each file starts with front matter: title, date, author (a key of
  `site/blog/authors.json`), categories (announcements, engineering, benchmarks, how-to), tags,
  summary, image, image_alt and draft. See the top of `dev/docs/blog.py`.
- For a personal byline, set the author's entry to `{"github": "username"}`.
  An optional `avatar` names a local image, such as `logos/steelcrab.png`.
  A team can set `maintainer` to the key of a personal author to show the profile beside its name.
- `{{n:2970}}` writes a number in the page's language (2,970 or 2.970).
- To show a measurement table as a chart, put `<!-- compare-columns: podbag docker -->`
  immediately above it. List the products in the same order as the columns after the
  metric name. Use `compare-rows` when the first column names the products. Start each
  plotted cell with a numeric placeholder and use the same unit within each metric.
  Readers can expand the original table. RSS includes the table directly.
- `draft: true` keeps a post out of the build.
- `python3 dev/docs/blog.py cards` draws the sharing pictures (`card-<lang>.png`).
- Check before a push:

```sh
python3 dev/docs/site.py _site
python3 -m unittest dev/docs/test_blog.py dev/docs/test_training.py
python3 dev/docs/check_links.py _site
```

## Add a Training module

Podbag Desktop and the CLI read the module list at `https://podbag.dev/training/catalog.json`.
A new module needs no app release.

- Put the file in `site/training/modules/<id>.podbag`. The `id` in the file must be the file
  name.
- The file is JSON in the `podbag-course-v1` format, at most 65,536 bytes. The rules are at the
  top of `dev/docs/training.py`.
- Add the id to `site/training/catalog.json`. The list order is the order in the apps and
  on `/training/`.
- Add its time in minutes to `"minutes"` in the same file: `[10]`, or `[10, 15]` for a
  range. `/training/` shows it.
- Write the guide as a blog post (see above). Point `translations.<lang>.url` in the module
  to it.
- The guide opens with its architecture picture, before the first `##` section: what the
  module builds. Add the guide to `dev/docs/training_diagrams.py`, run
  `python3 dev/docs/training_diagrams.py`, and put
  `![what it shows](architecture-<lang>-light.svg)` in each language. The checks fail without it.
- Run the checks above. The build stops on a bad module file and says why.
- After a deploy, Desktop shows the module after **Refresh** in **Training** or a restart.
  `podbag lab list` shows it in the CLI.
- To change a module, change its file. The apps see the new file by its SHA-256 and keep
  the completion record.

## Deploy it

- GitHub Actions deploys on every push to main, once a day, and by hand (Actions → Deploy →
  Run workflow).
- It needs two secrets: `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`. Without them, the
  job builds the site and stops.
- By hand, with the `cf` CLI logged in:

```sh
python3 dev/docs/site.py _site
(cd site && npm ci && npx cf deploy ../_site)
```

## License

Apache-2.0, like podbag. See [LICENSE](LICENSE).
