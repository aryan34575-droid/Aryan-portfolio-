# Aryan Mishra — Professional Data Analyst Portfolio

A responsive Next.js portfolio with project case studies, searchable/filterable work samples, skills, education, certificate previews, resume preview/download, contact links, mobile navigation and light/dark theme.

## Featured analytics work

- [Amazon India Sales Analytics](https://github.com/aryan34575-droid/amazon-india-sales-analytics) — 128K-row supplied marketplace export analysis with data-quality checks, category/month/state/status analysis, SQL companion queries, privacy-safe aggregate dashboard and executive brief.
- [Aryan Data Analyst Pro](https://github.com/aryan34575-droid/Aryan-Data-Analyst) — Python/Streamlit Excel and CSV analytics workspace with profiling, conservative cleaning, KPI summaries, trend/segment analysis, anomaly review and report exports. [Latest core test run: 8 passed](https://github.com/aryan34575-droid/Aryan-Data-Analyst/actions/runs/45853418469). These are unit tests on synthetic fixtures, not end-to-end production tests. The app exports DAX and Power Query helper assets; it does not create a .pbix file.
- [Tata Motors FY23–FY25 analysis](https://github.com/aryan34575-droid/tata-motors-fy23-fy25-data-analysis) — independent financial and business performance case study using public disclosures.
- [Tata iQ GenAI-Powered Data Analytics simulation](https://www.theforage.com/simulations/tata-iq/gen-ai-powered-data-analytics-2c4m) — completed Forage learning simulation; not employment.

## Run locally

```bash
npm install
npm run dev
```

Open http://localhost:3000.

## Production build

```bash
npm run build
```

The project is configured for static export (`out/`) and can be deployed on Vercel. Import the GitHub repository and use the default Next.js build settings. No environment variables are required.

## Personal assets

- `public/aryan-avatar.jpg` — profile image.
- `public/Aryan-resume.pdf` — generated from `scripts/build_resume_pdf.py`; the `.github/workflows/update-resume.yml` workflow refreshes the committed PDF when the generator changes.
- `public/certificates/` — certificate documents and page previews.

The Tata Motors analysis is independent work and is not affiliated with or endorsed by Tata Motors. The Tata iQ item is a completed job simulation, not employment. The Amazon sales export uses recorded Amount, not profit; see the repository's limitations and methodology notes.
