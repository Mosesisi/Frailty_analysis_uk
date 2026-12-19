#!/usr/bin/env python3
"""Frailty in England: reproducible analysis of published open data.
Sources (accessed Dec 2026):
- OHID Fingertips / Public Health Outcomes Framework via published JSNA profiles:
  emergency admissions due to falls 65+, hip fractures 65+.
- Published research summarised in Warwickshire Healthy Ageing JSNA (2026):
  frailty prevalence by age and sex.
No internal NHS data. Values below are transcribed published aggregates.
"""
import csv, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

falls = [("2010/11",2126),("2023/24",1983),("2024/25",1958)]  # per 100k, 65+, England
hip = [("2021/22",551.1),("2022/23",558.0),("2023/24",546.9),("2024/25",535.8)]
hip_age = [("65-79",233.8),("80+",1411.7),("65+ all",535.8)]  # 2024/25
prevalence_age = [("60-69",6.5),("90+",65.0)]  # % living with frailty, England research
prevalence_sex = [("Women",16.0),("Men",12.0)]

def pct_change(a,b): return round((b-a)/a*100,1)
summary = {
 "falls_65plus_2024_25_per_100k": 1958,
 "falls_change_2010_11_to_2024_25_pct": pct_change(2126,1958),
 "hip_65plus_2024_25_per_100k": 535.8,
 "hip_change_2022_23_to_2024_25_pct": pct_change(558.0,535.8),
 "hip_80plus_vs_65_79_ratio": round(1411.7/233.8,2),
 "frailty_prevalence_90plus_vs_60_69_ratio": round(65.0/6.5,1),
 "frailty_women_vs_men_pp": 4.0,
}
DATA.mkdir(exist_ok=True)
for name, rows, cols in [
 ("falls_admissions_england.csv",falls,["period","rate_per_100k_65plus"]),
 ("hip_fractures_england.csv",hip,["period","rate_per_100k_65plus"]),
 ("hip_fractures_by_age_2024_25.csv",hip_age,["age_group","rate_per_100k"]),
 ("frailty_prevalence.csv",prevalence_age+prevalence_sex,["group","prevalence_pct"]),
]:
    with open(DATA/name,"w",newline="") as f:
        w=csv.writer(f); w.writerow(cols); w.writerows(rows)
(DATA/"summary.json").write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
