import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
df = pd.read_csv(r"C:\Users\mustaf Hasan\OneDrive\Documents\22large-dataset (1).csv")

# Display the first few rows
print("First 5 rows of the dataset:")
print(df.head())
print("\n" + "="*500 + "\n")

# Explore the structure
print("Dataset structure:")
print(f"Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print("\nData types:")
print(df.dtypes)
print("\nMissing values:")
print(df.isnull().sum())
print("\n" + "="*50 + "\n")

# Clean the dataset (though dataset is already clean)
# For demonstration, let's check and clean if needed
if df.isnull().sum().sum() > 0:
    print("Cleaning missing values...")
    df = df.fillna()  # or use df.fillna() for specific strategies
else:
    print("No missing values found. Dataset is clean!")

    #Quiz_2 Basic data analysis
    # Basic statistics
print("Basic statistics for numerical columns:")
print(df.describe())
print("\n" + "="*50 + "\n")

# Group by species and compute means
print("Mean values by species:")
company_means = df.groupby('company').mean()
print(company67_means)
print("\n" + "="*50 + "\n")

# Additional grouping analysis
print("Additional analysis - Max values by Company:")
company_max = df.groupby('Company').max()
print(company_max)
print("\n" + "="*50 + "\n")

# Interesting findings
print("Interesting findings:")
print("1. The company has significantly smaller petal measurements")
print("2. The company has the largest average measurements across all features")
print("3. The company falls between Setosa and Virginica in most measurements")

# quiz_3   Data Visualization
# Set up the plotting style
plt.style.use('seaborn-v0_8')
fig, axes = plt.subplots(2, 2, figsize=(15, 12))
fig.suptitle('Iris Dataset Visualizations', fontsize=16, fontweight='bold')

# 1. Line chart - Trends across measurements (using index as pseudo-time)
axes[0, 0].plot(df.index[:50], df['sepal_length'][:50], label='Sepal Length', marker='o')
axes[0, 0].plot(df.index[:50], df['petal_length'][:50], label='Petal Length', marker='s')
axes[0, 0].set_title('Trend of Sepal and Petal Length (First 50 Samples)')
axes[0, 0].set_xlabel('Sample Index')
axes[0, 0].set_ylabel('Length (cm)')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# 2. Bar chart - Average measurements by species
species_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
company_means.T.plot(kind='bar', ax=axes[0, 1], color=species_colors)
axes[0, 1].set_title('Average Measurements by Iris Species')
axes[0, 1].set_xlabel('Measurement Type')
axes[0, 1].set_ylabel('Average Value (cm)')
axes[0, 1].legend(title='Species')
axes[0, 1].tick_params(axis='x', rotation=45)

# 3. Histogram - Distribution of sepal length
axes[1, 0].hist(df['sepal_length'], bins=15, color='skyblue', edgecolor='black', alpha=0.7)
axes[1, 0].set_title('Distribution of Sepal Length')
axes[1, 0].set_xlabel('Sepal Length (cm)')
axes[1, 0].set_ylabel('Frequency')
axes[1, 0].grid(True, alpha=0.3)

# 4. Scatter plot - Sepal length vs Petal length
colors = {'setosa': '#FF6B6B', 'versicolor': '#4ECDC4', 'virginica': '#45B7D1'}
for species, color in colors.items():
    species_data = df[df['species'] == species]
    axes[1, 1].scatter(species_data['sepal_length'], species_data['petal_length'], 
                      alpha=0.7, label=species, color=color, s=50)

axes[1, 1].set_title('Sepal Length vs Petal Length by Species')
axes[1, 1].set_xlabel('Sepal Length (cm)')
axes[1, 1].set_ylabel('Petal Length (cm)')
axes[1, 1].legend()
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Additional visualization - Correlation heatmap
plt.figure(figsize=(8, 6))
correlation_matrix = df.select_dtypes(include=[np.number]).corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Matrix of Numerical Features')
plt.tight_layout()
plt.show()