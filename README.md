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

## Why frailty is a problem — hospital impact
- **Correction on “a quarter of beds”:** published UK sources attribute *up to a quarter of hospital beds occupied by people with dementia* (not frailty alone). Frailty impact is larger in bed-days: older patients (65+) occupied **62% of hospital bed days** in 2014/15 (NAO), and frailty affects **over half of adults in hospital/care-home settings** (BGS).
- Severe frailty: **3.16× emergency admissions** and **7.26× inpatient days** vs non-frail; frailty associated with ~**1.0m extra emergency admissions** and **61.5m extra patient days/year** (Age and Ageing, CPRD England).
- Extra annual cost per person: **£561 mild, £1,209 moderate, £2,108 severe**; **£5.8bn/year UK** (2013/14 costs).
- Delayed discharge: NAO estimated **2.7m bed days** occupied by older patients no longer needing acute treatment, **£820m** gross cost; winter 2024/25 nearly **13,000 beds/day** medically fit for discharge, **1 in 7 beds** (Parliament/NHS England data).
- Deconditioning: older people can lose **5% muscle strength per day** in a hospital bed (NAO); longer stays raise functional decline, readmission and loss of independence.
- Average emergency inpatient stay for older patients **11.9 days** (NAO 2014/15).

Sources: BGS Joining the Dots; Han et al. Age and Ageing 2019; NAO Discharging older patients 2016; Health and Social Care Committee delayed-discharge letter 2025; dementia quarter-beds wording in BGS evidence to Parliament / peri-operative dementia guideline.
