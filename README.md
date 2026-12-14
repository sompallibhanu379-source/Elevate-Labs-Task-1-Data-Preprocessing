# Task 1 · Cleaning Titanic passenger records

The [Seaborn Titanic CSV](https://github.com/mwaskom/seaborn-data/blob/master/titanic.csv) has 891 rows. The script produces 775 complete numeric records in cleaned.csv and saves the 116 excluded rows in excluded.csv.

## Decisions

- Inspect audit.csv for types, unique counts and missing values. Fill 177 missing ages with the median (28) and flag those rows. Fill two missing departure ports with the most frequent port (S).
- Omit deck because 688 entries are missing. Exclude alive because it reveals the target, survived. Use the original passenger fields instead of redundant labels such as class and embark_town.
- Filter fares once using the original quartiles and 1.5 times the interquartile range. The upper cutoff is 65.6344. Lower-panel dots reflect recalculated quartiles. Repeating the filter would keep removing valid passengers.
- Encode class, sex and port as indicators with first class, female and C as reference levels. Standardize age, family counts and fare using the retained means and population standard deviations in scaling.csv. Keep survived binary.

![Fare distribution before and after filtering, with independent axes](fare_filter.png)

High fares may be genuine. Filtering changes the observed survival rate from 38.4% to 33.9%. For prediction, compare with an unfiltered baseline and learn all preprocessing statistics on training rows only. This exercise prepares data without fitting a model.

## Run in Cursor on macOS

Open the extracted folder containing requirements.txt. Choose Terminal → New Terminal. Run each line in order with Python 3.11 or 3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python preprocess.py
```

The outputs are included. Running the script regenerates them. See [Interview.md](Interview.md) for eight practice questions.
