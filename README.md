# Portfolio site

Source for a GitHub Pages portfolio built with MkDocs Material.

## Publish

1. Create a public repo named `snair-home.github.io` (lowercase) and push this folder to `main`.
2. In the repo, go to Settings → Pages and set Source to **GitHub Actions**.
3. Push to `main`. The workflow in `.github/workflows/pages.yml` builds and deploys the site.
4. `site_url` is already set to https://snair-home.github.io/.

## Preview locally

```bash
pip install -r requirements.txt
mkdocs serve
```

## Editing

- Content lives in `docs/`. Edit the Markdown and push.
- `docs/llms.txt` is a plain-text summary for agents; keep it in step with the pages.
- Search for `TODO` to find placeholders: LinkedIn, contact email, metrics and a public AI example.

## Before you publish

Keep employer-specific names, ticket IDs, account IDs, bucket names, hostnames, partner names and dates out of the content. The site is public and indexed.
