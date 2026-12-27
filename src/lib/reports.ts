import { getCollection } from 'astro:content';

/** Maps a report slug to the href of its Part 2, for reports that have one. */
export async function getNumbersHrefs(): Promise<Map<string, string>> {
  const numbers = await getCollection('numbers');
  return new Map(numbers.map((n) => [n.data.report, `/reports/${n.data.report}/numbers`]));
}

/** Every published report, in report-number order. */
export async function getPublishedReports() {
  const published = await getCollection('reports', ({ data }) => data.status === 'published');
  return published.sort((a, b) => a.data.reportNumber.localeCompare(b.data.reportNumber));
}

/**
 * The newest published report, for the homepage. Drafts and upcoming
 * reports are skipped. Reports have no title field (their page headline is
 * the city name), so the title is the first section heading in the body.
 */
export async function getLatestReport() {
  const latest = (await getPublishedReports())
    .reverse()
    .sort((a, b) => (b.data.publishDate?.getTime() ?? 0) - (a.data.publishDate?.getTime() ?? 0))[0];
  if (!latest) return null;

  const { city, dek, cardDek } = latest.data;
  const { headings } = await latest.render();

  return {
    ...latest.data,
    title: headings.find((h) => h.depth === 2)?.text ?? city,
    summary: cardDek ?? dek,
    href: `/reports/${latest.slug}`,
  };
}
