import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 0. Load Dataset and Basic Inspection
# ---------------------------------------------------------
print("Loading dataset...")
df = pd.read_csv("WorldEnergy.csv")

# Filter out aggregate regions (like 'World', 'Europe') to avoid huge outliers.
# Real countries typically have an ISO code.
df_countries = df.dropna(subset=['iso_code'])

cols_of_interest = [
    'country', 'year', 'primary_energy_consumption',
    'gdp', 'greenhouse_gas_emissions', 'renewables_share_energy'
]

# ---------------------------------------------------------
# 1. Univariate Visualizations
# ---------------------------------------------------------
# Histogram: Fixed the scale issue using log_scale=True
plt.figure(figsize=(10, 6))
sns.histplot(df_countries['primary_energy_consumption'].dropna(),
             kde=True, color='skyblue', log_scale=True)
plt.title('Distribution of Primary Energy Consumption (Log Scale)')
plt.xlabel('Primary Energy Consumption (TWh) - Log Scale')
plt.ylabel('Frequency')
plt.show()

# Filter for a few major countries for clearer categorical comparison
major_countries = ['United States', 'China', 'India', 'Germany', 'Brazil']
df_major = df_countries[df_countries['country'].isin(major_countries)]

# Boxplot
plt.figure(figsize=(10, 6))
sns.boxplot(x='country', y='primary_energy_consumption', data=df_major)
plt.title('Primary Energy Consumption Distribution (Major Countries)')
plt.xlabel('Country')
plt.ylabel('Primary Energy Consumption (TWh)')
plt.show()

# ---------------------------------------------------------
# 2. Bivariate Visualizations
# ---------------------------------------------------------
# Lineplot
plt.figure(figsize=(10, 6))
sns.lineplot(x='year', y='primary_energy_consumption', hue='country', data=df_major, errorbar=None)
plt.title('Primary Energy Consumption Over Time')
plt.xlabel('Year')
plt.ylabel('Primary Energy Consumption (TWh)')
plt.legend(title='Country')
plt.show()

# Scatterplot
plt.figure(figsize=(10, 6))
sns.scatterplot(x='gdp', y='greenhouse_gas_emissions', hue='country', data=df_major, s=50)
plt.title('GDP vs Greenhouse Gas Emissions')
plt.xlabel('GDP')
plt.ylabel('Greenhouse Gas Emissions')
plt.legend(title='Country')
plt.show()

# ---------------------------------------------------------
# 3. Multivariate Visualizations
# ---------------------------------------------------------
numeric_cols = ['primary_energy_consumption', 'greenhouse_gas_emissions', 'renewables_share_energy', 'gdp']
df_numeric = df_major[numeric_cols].dropna()

# Pairplot
pair_plot = sns.pairplot(df_numeric, diag_kind='kde', plot_kws={'alpha': 0.6})
pair_plot.figure.suptitle('Pairplot of Key Energy Metrics', y=1.02)
plt.show()

# Heatmap
plt.figure(figsize=(8, 6))
corr = df_numeric.corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
plt.title('Correlation Heatmap of Energy Metrics')
plt.show()

print("EDA completed.")