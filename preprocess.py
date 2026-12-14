"""Clean passenger data and document the effect of a fare filter."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

root = Path(__file__).resolve().parent
raw = pd.read_csv(root / 'titanic.csv')
audit = pd.DataFrame({'type': raw.dtypes, 'missing': raw.isna().sum(),
                      'unique_known': raw.nunique()})
audit.to_csv(root / 'audit.csv')
print(audit)
# Explicit selection excludes alive, which reveals the target.
df = raw[['survived','pclass','sex','age','sibsp','parch','fare','embarked']].copy()
df['age_missing'] = df.age.isna().astype(int)
df['age'] = df.age.fillna(df.age.median())
df['embarked'] = df.embarked.fillna(df.embarked.mode().iloc[0])

# Apply the original IQR fences once. Preserve excluded rows for review.
q1, q3 = df.fare.quantile([.25, .75])
margin = 1.5 * (q3 - q1)
keep = df.fare.between(q1 - margin, q3 + margin)
raw.loc[~keep].to_csv(root / 'excluded.csv', index_label='source_row')
clean = df.loc[keep].copy()
print('Upper fence, excluded, retained:', q3 + margin, (~keep).sum(), len(clean))
print('Survival before and after:', df.survived.mean(), clean.survived.mean())
sns.set_theme(style='whitegrid')
fig, axes = plt.subplots(2, 1, figsize=(9, 4.8), layout='constrained')
for ax, frame, label in zip(axes, [df, clean], ['All passengers', 'After filtering']):
    sns.boxplot(data=frame, x='fare', ax=ax, color='#44b4ac', fliersize=3)
    ax.axvline(q3 + margin, color='#bf532c', ls='--', label='Original upper fence')
    ax.set(title=f'{label}  •  {len(frame)} rows', xlabel='Fare', yticks=[])
    ax.legend(loc='upper right', fontsize=8)
fig.savefig(root / 'fare_filter.png', dpi=150)
# Encode nominal fields and passenger class. Keep binary flags unchanged.
clean = pd.get_dummies(clean, columns=['pclass','sex','embarked'], drop_first=True, dtype=int)
numeric = ['age','sibsp','parch','fare']
means, scales = clean[numeric].mean(), clean[numeric].std(ddof=0)
pd.DataFrame({'mean': means, 'std': scales}).to_csv(root / 'scaling.csv')
clean[numeric] = (clean[numeric] - means) / scales
assert np.isfinite(clean.to_numpy()).all()
assert np.allclose(clean[numeric].mean(), 0) and np.allclose(clean[numeric].std(ddof=0), 1)
assert clean.survived.equals(raw.loc[keep, 'survived'])
clean.to_csv(root / 'cleaned.csv', index=False)
