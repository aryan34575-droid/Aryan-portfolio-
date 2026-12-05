# Aryan Mishra — Professional Data Analyst Portfolio

A responsive Next.js portfolio with project case studies, searchable/filterable work samples, skills, education, certificate previews, resume preview/download, contact links, mobile navigation and light/dark theme.

## Featured projects

- [Amazon India Sales Analytics](https://github.com/aryan34575-droid/amazon-india-sales-analytics) — 128K-row supplied marketplace export analysis with data-quality checks, Pandas EDA, SQL/DuckDB reconciliation code, privacy-safe dashboard outputs and an executive brief. The recorded Amount field is not profit.
- [Aryan Data Analyst Pro](https://github.com/aryan34575-droid/Aryan-Data-Analyst) — Python/Streamlit Excel and CSV analytics workspace with profiling, KPI summaries, trend/segment analysis, anomaly review and report exports. It exports DAX and Power Query helper assets; it does not create a .pbix file.
- [Tata Motors FY23–FY25 analysis](https://github.com/aryan34575-droid/tata-motors-fy23-fy25-data-analysis) — independent financial and business performance case study using public disclosures, with an Excel workbook, segment analysis, YoY review and source register.
- [ResolveAI Support Automation](https://github.com/aryan34575-droid/resolveai-support-automation) — Python/GitHub Actions workflow for evidence-based issue triage, priority and sentiment classification, routing recommendations and human-reviewed response drafts. Synthetic data is used for testing; no real-company deployment is claimed.
- [Instagram Automation Studio](https://github.com/aryan34575-droid/my-automation-studio) — React/Vite dashboard and Express API for Instagram OAuth and media-publishing workflows. Actual publishing requires Meta app setup, eligible account authorization and private environment variables; live publishing is not claimed.

The portfolio presents these five repositories as selected work, not as a ranking by GitHub stars or independent code audit.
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
