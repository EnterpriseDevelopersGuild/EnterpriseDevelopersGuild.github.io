# Enterprise Developers Guild

The archive of the Enterprise Developers Guild (1998–2020), a volunteer user group in Charlotte, NC. Built with [Jekyll](https://jekyllrb.com) and the [Minimal Mistakes](https://mmistakes.github.io/minimal-mistakes/) theme, and hosted on GitHub Pages.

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
| `_posts/` | Every post from the WordPress site, in Markdown |
| `index.html`, `_layouts/landing.html` | Homepage |
| `archive.md` | Archive page, grouped by year |
| `_sass/_guild.scss`, `assets/css/main.scss` | Logo colors and styles |
| `wp-content/uploads/` | Original images and slides, at their old WordPress paths so existing links keep working |

Meeting posts list the date, speakers, and sponsor under `meeting:` in their front matter.

## Deploying

Pushing to `main` runs `.github/workflows/pages.yml`, which builds and publishes the site.

## Checking links

`.github/workflows/link-check.yml` checks every external link on the 1st of each month and opens an issue if any are broken or now lead to a different site. To run it yourself:

```bash
python3 scripts/check_links.py
```

If a flagged redirect is fine, add it to `scripts/known_redirects.txt`.
