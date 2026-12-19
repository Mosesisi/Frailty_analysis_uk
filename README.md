# Frailty in England — Open Data Analysis

By **Moses Ewaleifoh** — MSc Project Management, NHS programme delivery / PMO.

An analysis of frailty in England using **published open data only** (OHID Fingertips aggregates and published prevalence research). No internal NHS data, no site-level figures.

## Key findings
- Emergency admissions due to falls (65+): **1,958 per 100,000** in 2024/25, down **7.9%** from 2,126 in 2010/11.
- Hip fractures (65+): **535.8 per 100,000** in 2024/25, down 4.0% since 2022/23.
- Hip-fracture rate at **80+ is 6.0×** the rate at 65–79 (1,411.7 vs 233.8 per 100,000).
- Frailty prevalence rises from **6.5% (60–69)** to **65% (90+)**; women 16% vs men 12%.

## Contents
- `analysis/analysis.py` — reproducible Python (standard library only), writes CSVs + `data/summary.json`
- `data/` — published aggregate datasets
- `dashboard/index.html` — static dashboard (open in any browser)
- `presentation/index.html` — slide deck (print to PDF)
- `docs/linkedin-project.md` — LinkedIn project entry draft

## Run
```bash
python3 analysis/analysis.py
```

## Sources
- OHID Fingertips / Public Health Outcomes Framework, published JSNA profiles: emergency admissions due to falls 65+; hip fractures 65+ (England, 2024/25).
- Warwickshire Healthy Ageing JSNA (2026), summarising published research on frailty prevalence by age and sex.
- NHS England, *Supporting people living with frailty* / Electronic Frailty Index (context).

## Licence
MIT. Data remains © its publishers under Open Government Licence where applicable.
