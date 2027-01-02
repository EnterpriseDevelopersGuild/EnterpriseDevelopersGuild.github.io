# Enterprise Developers Guild

[![Website status](https://img.shields.io/website?url=https%3A%2F%2Fdevelopersguild.org&label=website)](https://developersguild.org)
[![Link check](https://github.com/EnterpriseDevelopersGuild/EnterpriseDevelopersGuild.github.io/actions/workflows/link-check.yml/badge.svg?branch=main)](https://github.com/EnterpriseDevelopersGuild/EnterpriseDevelopersGuild.github.io/actions/workflows/link-check.yml)

**<https://developersguild.org>**

The archive of the Enterprise Developers Guild, a volunteer user group for Microsoft-centric developers in Charlotte, North Carolina. The Guild met from 1998 to 2020 and closed in 2023.

Built with [Jekyll](https://jekyllrb.com) and the [Minimal Mistakes](https://mmistakes.github.io/minimal-mistakes/) theme, and hosted on GitHub Pages. [Carolina Code Camp](https://github.com/EnterpriseDevelopersGuild/CodeCamp) and [Spark Conference](https://github.com/EnterpriseDevelopersGuild/SparkConf) have their own repositories.

## Run it locally

Requires the Ruby version in `.ruby-version`.

```bash
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000>.

## Where things are

| Path | What it is |
| --- | --- |
| `_posts/` | Every post from the old WordPress site, plus earlier meetings and events restored from the [Internet Archive](https://web.archive.org), in Markdown |
| `index.html`, `_layouts/landing.html` | Homepage |
| `archive.md` | Archive page, grouped by year |
| `_includes/page__hero.html` | The large photo at the top of a post |
| `_sass/_guild.scss`, `assets/css/main.scss` | Logo colors and styles |
| `wp-content/uploads/` | Original images and slides, at their old WordPress paths so existing links keep working |

Meeting posts list the date, speakers, and sponsor under `meeting:` in their front matter:

```yaml
meeting:
  date: "2000-08-08"
  speakers:
    - "Mark Wilson"
    - "Bill Jones Jr."
  sponsor: "SMCI"
```

A post with a large photo at the top needs the photo's size, so the page doesn't jump as it loads:

```yaml
header:
  image: /wp-content/uploads/2017/01/guild200_01.jpg
  image_width: 2048
  image_height: 1304
  image_copies: [800, 1200] # optional widths; these are guild200_01-800.jpg and guild200_01-1200.jpg
```

## Corrections and additions

Were you there? See [CONTRIBUTING.md](CONTRIBUTING.md) for how to correct a post or fill in a missing speaker, sponsor, or description.

## Making changes

Changes to `main` go through a pull request. `.github/workflows/test-build.yml` builds the site and checks that every internal link and image works, and it must pass before merging. To run the same checks yourself:

```bash
bundle exec jekyll build --strict_front_matter
python3 scripts/check_site.py _site
```

Merging runs `.github/workflows/pages.yml`, which publishes the site.

## Checking links to other sites

`.github/workflows/link-check.yml` checks every external link on the 1st of each month and opens an issue if any are broken or now lead to a different site. The badge at the top turns red until they're fixed. To run it yourself:

```bash
python3 scripts/check_links.py
```

If a flagged redirect is fine, add it to `scripts/known_redirects.txt`.

## Rights

Posts, slides, photos, and logos belong to their respective owners. They are kept here as a historical record and aren't offered for reuse without the owner's permission.
