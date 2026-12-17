// Every trade note is a Markdown file in src/content/trades. The settings at the top of
// each file fill in the page; the text below them is the write-up.
import { withCharts } from './research.js';

const files = import.meta.glob('../content/trades/*.md', { eager: true });

const num = (n, d = 1) => n.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });

const load = (f) => {
  const t = f.frontmatter;
  const short = /short/i.test(t.direction);
  const entry = t.entry.price;
  const riskPts = Math.abs(t.stop - entry);
  const rewardPts = Math.abs(entry - t.target);
  // Result per contract, only once the trade is closed.
  // Measured from the actual fill, against the original stop.
  let result = null;
  if (t.exit?.price) {
    const fill = t.entry.fill ?? entry;
    const pts = short ? fill - t.exit.price : t.exit.price - fill;
    result = { pts, usd: pts * t.perPoint, r: pts / Math.abs(t.stop - fill) };
  }
  return {
    ...t,
    short,
    riskPts,
    rewardPts,
    rr: rewardPts / riskPts,
    result,
    accountLabel: t.account === 'real' ? 'Real account' : 'Simulated',
    body: async () => withCharts(await f.compiledContent()),
  };
};

// Newest first.
export const trades = Object.values(files)
  .map(load)
  .sort((a, b) => (b.written ?? '').localeCompare(a.written ?? ''));

export const price = (n) => num(n, 1);
export const dollars = (n) => (n < 0 ? '\u2212$' : '$') + Math.abs(n).toLocaleString('en-US', { maximumFractionDigits: 0 });
export const signedPts = (n) => (n >= 0 ? '+' : '\u2212') + num(Math.abs(n), 1);
export const signedR = (n) => (n >= 0 ? '+' : '\u2212') + Math.abs(n).toFixed(2) + 'R';

// "Open", "Closed, win", "Closed, loss"
export const statusTag = (t) =>
  !t.result ? { cls: 'open', label: 'Open' } : t.result.pts >= 0 ? { cls: 'win', label: 'Closed, gain' } : { cls: 'loss', label: 'Closed, loss' };

export const planLine = (t) =>
  `${t.direction} at ${price(t.entry.price)} · stop ${price(t.stop)} · target ${price(t.target)}`;
