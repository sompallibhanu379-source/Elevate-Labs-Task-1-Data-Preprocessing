# Interview practice · Preprocessing

1. **Types of missingness?** MCAR means unrelated to the data. MAR means observed fields explain the missingness. MNAR means the missing value itself still matters after considering observed fields.
2. **Categorical variables?** Use indicators for unordered values such as departure ports. Use ordered codes when the order is meaningful.
3. **Normalization vs standardization?** Min–max normalization maps a training range to 0–1. Standardization subtracts the mean and divides by the standard deviation.
4. **How do you detect outliers?** Check boxplots and flag values beyond Q1 − 1.5 × IQR or Q3 + 1.5 × IQR. Check if they are valid before removal.
5. **Why preprocess?** Missing values and raw text can prevent training. Scale differences can dominate distance calculations.
6. **One-hot vs label encoding?** One-hot creates binary columns. Label encoding assigns an integer to each class, often for the target. Arbitrary numeric feature codes can imply false order.
7. **Class imbalance?** Use a stratified split, consider class weights or resample only training data, and check precision and recall.
8. **Can preprocessing affect accuracy?** Yes. Including alive would reveal survival and inflate performance. Removing high fares also changes the class mix.
