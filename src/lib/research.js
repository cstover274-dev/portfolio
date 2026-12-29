// Every report is a Markdown file in src/content/research. The settings at the top of
// each file (between the --- lines) fill in the page; the text below them is the report.
const files = import.meta.glob('../content/research/*.md', { eager: true });

// Figures are SVG files in src/charts. A line like [[chart:aar-selloff]] in a report places one.
const charts = import.meta.glob('../charts/*.svg', { query: '?raw', import: 'default', eager: true });
const chart = (name) => charts[`../charts/${name}.svg`] ?? '';
export const withCharts = (html) =>
  html.replace(/<p>\[\[chart:([\w-]+)\]\]<\/p>/g, (_, name) => `<figure>${chart(name)}</figure>`);

const load = (f) => ({
  ...f.frontmatter,
  body: async () => withCharts(await f.compiledContent()),
});

// Newest first, by the latest of published or revised.
const latest = (r) => r.updated ?? r.published ?? '';
export const reports = Object.values(files)
  .map(load)
  .sort((a, b) => latest(b).localeCompare(latest(a)));

// Earlier versions of revised reports, in src/content/research-archive. Each has a `version` date.
const old = import.meta.glob('../content/research-archive/*.md', { eager: true });
export const archived = Object.values(old).map(load);

// "Underweight, target $370" -> "Underweight"
export const ratingWord = (rating) => (rating ?? '').split(',')[0].trim();
