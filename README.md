# Equity research

The code and reports behind collinstover.com: long-form equity research on public companies.

## How it's organized

- `src/content/research/` has one Markdown file per report. `HOW-TO-ADD-A-REPORT.txt` in that folder lists the settings each file needs.
- `src/charts/` has the figures used in reports, drawn by the scripts in `scripts/`.
- `src/data/schedule.json` lists when the covered companies report results.
- `src/pages/` has the page templates.

## Adding a report

Add a Markdown file to `src/content/research/` and push to main. The site rebuilds on its own.

## Running it locally

```
npm install
npm run dev
```

Nothing on this site is investment advice.
