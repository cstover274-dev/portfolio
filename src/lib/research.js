// Every holding's write-up is a Markdown file in src/content/holdings, and write-ups on
// companies I don't own are in src/content/research. The settings at the top of each
// file (between the --- lines) fill in the page.
const files = import.meta.glob('../content/holdings/*.md', { eager: true });
const otherFiles = import.meta.glob('../content/research/*.md', { eager: true });

// Figures are SVG files in src/charts. A line like [[chart:aar-selloff]] in a write-up places one.
const charts = import.meta.glob('../charts/*.svg', { query: '?raw', import: 'default', eager: true });
const chart = (name) => charts[`../charts/${name}.svg`] ?? '';

const load = (f) => ({
  ...f.frontmatter,
  body: async () =>
    (await f.compiledContent()).replace(/<p>\[\[chart:([\w-]+)\]\]<\/p>/g, (_, name) => `<figure>${chart(name)}</figure>`),
});

export const writeups = Object.values(files).map(load);
export const otherResearch = Object.values(otherFiles)
  .map(load)
  .sort((a, b) => (b.published ?? '').localeCompare(a.published ?? ''));
export const writeupFor = (ticker) => writeups.find((w) => w.ticker === ticker);
