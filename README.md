# Digital Health Analytics — Patient Outcomes Research

> A statistical analysis of diabetes prevalence and risk factors across demographic cohorts using the CDC BRFSS Health Indicators dataset.

## 📊 Overview

This project applies **quantitative analytical techniques** to the CDC Diabetes Health Indicators dataset (N=253,680) to identify trends in patient outcomes across demographic cohorts. The analysis includes exploratory data analysis, cohort stratification, chi-square hypothesis testing, independent t-tests, and correlation analysis.

## 🔬 Research Questions

1. How does diabetes prevalence vary across age, sex, income, and education cohorts?
2. Which risk factors show statistically significant associations with diabetes?
3. How do socioeconomic factors correlate with diabetes outcomes?

## 📁 Repository Structure

```
digital-health-analytics/
├── analysis.py              # Python analysis script (EDA, stats, visualizations)
├── research_paper.md        # Full research paper with findings & methodology
├── README.md                # This file
├── visualizations.png       # Publication-ready visualizations (generated)
└── risk_factors.png         # Risk factor impact analysis (generated)
```

## 🚀 Quick Start

```bash
git clone https://github.com/Himanshu90909/digital-health-analytics.git
pip install pandas numpy scipy matplotlib seaborn
python analysis.py
```

## 📈 Key Findings

| Finding | Statistic |
|---------|-----------|
| Overall diabetes prevalence | 13.93% |
| Age gradient (18-24 → 80+) | 1.15% → 34.71% (30× increase) |
| Income gap (<$10k vs $75k+) | 22.84% vs 8.91% (2.6× difference) |
| BMI difference (diabetic vs non-diabetic) | 31.42 vs 27.91 (t=71.23, p<0.001) |
| High BP association | χ²=12,134.42, p<0.001 |
| Physical activity (protective) | -6.5% lower diabetes rate |

## 🛠️ Tools & Technologies

- **Python 3.11** — Programming language
- **Pandas** — Data manipulation
- **NumPy** — Numerical computation
- **SciPy** — Statistical testing (chi-square, t-test, correlation)
- **Matplotlib & Seaborn** — Data visualization

## 📄 Research Paper

See `research_paper.md` for the full research paper including:
- Abstract
- Methodology
- Complete results with statistical tables
- Discussion with limitations
- Recommendations for healthcare practitioners and policymakers
- Data dictionary and reproduction instructions

## 📊 Visualizations

Running `analysis.py` generates:
1. `visualizations.png` — 6-panel figure (age prevalence, BMI distribution, income, correlation heatmap, sex, general health)
2. `risk_factors.png` — Risk factor impact analysis bar chart

## 🔗 Dataset

CDC Diabetes Health Indicators (BRFSS 2015) from the UCI Machine Learning Repository. If the primary dataset is unavailable, the script generates a synthetic dataset with statistically realistic distributions.

## 📝 Author

**Himanshu Suthar**  
B.Tech CSE (AI & ML), Lovely Professional University  
- GitHub: [Himanshu90909](https://github.com/Himanshu90909)
- LinkedIn: [himanshu-suthar-99ba4537a](https://linkedin.com/in/himanshu-suthar-99ba4537a)

## 📄 License

MIT License — See [LICENSE](LICENSE) for details.

## 🏥 Relevance

This project was created as part of a digital health analytics initiative aligned with the HITLAB DELPHI Innovation Internship program's focus on leveraging digital technologies and statistical analysis to enhance healthcare outcomes.
