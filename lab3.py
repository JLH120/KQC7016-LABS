import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from statsmodels.formula.api import ols
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# Load dataset
print("Loading dataset...")
df = pd.read_csv('WorldEnergy.csv')

# Select representative countries
target_countries = ['United States', 'China', 'India', 'Germany', 'Japan', 'Brazil']
df_filtered = df[(df['country'].isin(target_countries)) & (df['year'] >= 2000) & (df['year'] <= 2020)].copy()

# Drop missing values
cols_needed = ['gdp', 'primary_energy_consumption', 'greenhouse_gas_emissions']
df_filtered = df_filtered.dropna(subset=cols_needed)

df_filtered['GDP_Level'] = "GDP_" + (np.round(df_filtered['gdp'] / 5e12) * 5).astype(int).astype(str)
df_filtered['Energy_Level'] = "Energy_" + (np.round(df_filtered['primary_energy_consumption'] / 10000) * 10000).astype(int).astype(str)

print("\n--- Preview Prepared Dataset ---")
print(df_filtered[['GDP_Level', 'Energy_Level', 'greenhouse_gas_emissions']].head())

# Boxplot Visualization
plt.figure(figsize=(10, 6))
sns.boxplot(x='GDP_Level', y='greenhouse_gas_emissions', hue='Energy_Level', data=df_filtered)
plt.title('Emissions by GDP Level and Energy Level')
plt.ylabel('Greenhouse Gas Emissions (MtCO2e)')
plt.show()

# One-Way ANOVA
print("\n--- One-Way ANOVA (Factor: GDP_Level) ---")
model_1way = ols('greenhouse_gas_emissions ~ C(GDP_Level)', data=df_filtered).fit()
anova_1way = sm.stats.anova_lm(model_1way, typ=2)
print(anova_1way)

# Tukey's HSD Test
print("\n--- Tukey's HSD Test ---")
tukey_result = pairwise_tukeyhsd(df_filtered['greenhouse_gas_emissions'], df_filtered['GDP_Level'], alpha=0.05)
print(tukey_result)

# Two-Way ANOVA
print("\n--- Two-Way ANOVA (GDP_Level x Energy_Level) ---")
model_2way = ols('greenhouse_gas_emissions ~ C(GDP_Level) * C(Energy_Level)', data=df_filtered).fit()
anova_2way = sm.stats.anova_lm(model_2way, typ=2)
print(anova_2way)

# Interaction Plot
plt.figure(figsize=(10, 6))
sns.pointplot(x='GDP_Level', y='greenhouse_gas_emissions', hue='Energy_Level', data=df_filtered,
              errorbar='sd', dodge=True, capsize=.1)
plt.title('Interaction between GDP and Energy on Emissions')
plt.ylabel('Greenhouse Gas Emissions (MtCO2e)')
plt.show()

# Assumption Checks
print("\n--- Assumption Checks ---")
residuals = model_2way.resid
shapiro_test = stats.shapiro(residuals)
print("Shapiro-Wilk Test:", shapiro_test)

# Homogeneity of Variance (Levene’s Test)
energy_levels = df_filtered['Energy_Level'].unique()
if len(energy_levels) >= 2:
    levene_test = stats.levene(
        df_filtered[df_filtered['Energy_Level'] == energy_levels[0]]['greenhouse_gas_emissions'],
        df_filtered[df_filtered['Energy_Level'] == energy_levels[1]]['greenhouse_gas_emissions']
    )
    print("Levene’s Test:", levene_test)