# -plp-capstone--Track-B---Peter-Chelimo-

# PesaPap — Acquisition Channel Value & Retention Analysis
**Track B — Fintech & Mobile Money | PLP Capstone**

## Business problem
PesaPap's Head of Growth must allocate Q2 acquisition budget across four
channels (Referral, Social, Agent, Search) and decide whether to roll out a
new onboarding treatment.

## Decision informed
Reallocate Q2 acquisition spend across channels; roll out (or not) treatment B.

## Analytical questions
1. Which channel delivers the highest 90-day retained value per user?
2. What does cohort retention look like by signup month and channel?
3. Which RFM segments are high-value, and which are high-value-at-risk?
4. Does the onboarding treatment (A/B) lift conversion, and by how much?
5. Where is 90-day churn concentrated — channel, county, or tenure?

## Success criteria
A channel-level retained-value ranking, a retention curve showing drop-off,
and a defensible A/B read (direction, magnitude, p-value, CI).

## Key findings
1. <TopChannel> leads on 90-day value per user; <LowChannel> trails.
2. Retention falls sharpest in month 1 across all channels.
3. Champions are a minority of users but a majority of revenue; a sizeable
   At-Risk High-Value segment exists.
4. Treatment B lifts conversion significantly (p < 0.05).
5. Churn is concentrated in <County> (Q5).

## Tools
Python (pandas, numpy, matplotlib, seaborn, scipy), SQLite, SQL, Looker Studio.

## Repository Structure
data/ generator.py, raw+clean CSVs, pesapap.db, README.md
src/ cleaning.py
notebooks/ 01_cleaning.ipynb, 02_eda.ipynb, 03_analysis.ipynb
sql/ queries.sql
reports/ executive_summary.md, visual_report.pdf, slides.pdf,
stakeholder_summary.xlsx

## How to run
1. `pip install -r requirements.txt`
2. Run notebooks in order 01 → 02 → 03. Each is self-contained in Colab
   (Drive-based bootstrap; see `data/README.md`).
3. `01` writes `data/pesapap.db` + clean CSVs; `03` writes
   `reports/stakeholder_summary.xlsx`.


## Author
<Peter Kimutai>
