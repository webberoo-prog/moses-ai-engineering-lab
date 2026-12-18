# V3.1 Professional Engineering Portfolio

Moses Liu’s static engineering portfolio covers solar EPC, RTK/GIS surveying, cost analysis and applied AI. The six pages are available in English, Simplified Chinese and Persian.

## Pages

| Page | Content |
| --- | --- |
| `index.html` | Overview, capabilities and working principles |
| `projects.html` | Selected work and study status |
| `profile.html` | Professional focus and publication boundaries |
| `case-rtk.html` | PV surveying and layout workflow |
| `case-epc.html` | Solar EPC engineering coordination |
| `case-cost.html` | EPC cost analysis model |

## Run locally

Use Python 3 to serve the repository root.

```sh
python -m http.server 4173
```

Open `http://localhost:4173`. The site also works on GitHub Pages when published from the repository root.

## Languages and layout

The language selector stores the choice under `moses-lang` in local storage. English is the default when no preference is available. The selector updates the document language, direction, page text and metadata. Persian uses RTL layout and the locally hosted Vazirmatn font. Technical abbreviations and email addresses are isolated with `bdi`.

The English HTML and metadata remain available without JavaScript. Translations are client-side and share the same URLs. Search engines may index only the English content.

## Edit and build

Edit the three-language entries and page templates in `scripts/build.py`, then run

```sh
python scripts/build.py
```

This regenerates the six HTML files and `assets/i18n.js`. Commit the generated files with the source changes. Layout styles live in `assets/site.css` and language switching in `assets/site.js`. The font license is in `assets/Vazirmatn-OFL.txt`.

## Tests

Install Node.js, Python 3 and the project dependencies, then run

```sh
npm ci
npx playwright install chromium
npm test
```

To use an existing Chrome or Chromium installation, set `BROWSER_PATH` to its executable path before running the tests. The browser tests cover all six pages in three languages at 320px, 375px and 1440px, navigation, local links, persistence, document direction, metadata and technical text isolation.

## Accuracy

The visual refresh uses cropped artwork from the supplied design reference. The images are decorative illustrations and do not depict verified project sites or outcomes.

The portfolio describes work domains and distinguishes practical involvement from analytical studies. It omits unverified credentials, employment dates, delivery metrics, client identities, site coordinates, confidential drawings and supplier quotations.
