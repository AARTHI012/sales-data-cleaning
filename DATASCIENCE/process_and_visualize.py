import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

def clean_data(df):
    print("--- Initial Data Info ---")
    print(df.info())
    print("\n--- Initial Missing Values ---")
    print(df.isnull().sum())
    
    # 1. Handle Duplicates
    print(f"\nFound {df.duplicated().sum()} duplicate rows. Removing them...")
    df_cleaned = df.drop_duplicates()
    
    # 2. Handle Missing Values
    print("Handling missing values...")
    # Fill numeric columns with median
    df_cleaned['Quantity'] = df_cleaned['Quantity'].fillna(df_cleaned['Quantity'].median())
    df_cleaned['Price'] = df_cleaned['Price'].fillna(df_cleaned['Price'].median())
    # Fill categorical columns with mode
    df_cleaned['Category'] = df_cleaned['Category'].fillna(df_cleaned['Category'].mode()[0])
    
    # 3. Handle Outliers using IQR (Interquartile Range)
    print("Handling outliers...")
    def cap_outliers(series):
        Q1 = series.quantile(0.25)
        Q3 = series.quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        return series.clip(lower=lower_bound, upper=upper_bound)
    
    # To avoid SettingWithCopyWarning, we operate safely on the dataframe
    df_cleaned = df_cleaned.copy()
    df_cleaned['Price'] = cap_outliers(df_cleaned['Price'])
    df_cleaned['Quantity'] = cap_outliers(df_cleaned['Quantity'])
    
    # For CustomerAge, cap it at a reasonable maximum age (e.g., 100)
    df_cleaned.loc[df_cleaned['CustomerAge'] > 100, 'CustomerAge'] = df_cleaned['CustomerAge'].median()
    
    # Feature Engineering: Add Total Sales column
    df_cleaned['TotalSales'] = df_cleaned['Quantity'] * df_cleaned['Price']
    
    print("\n--- Cleaned Data Info ---")
    print(df_cleaned.info())
    
    return df_cleaned

def visualize_data(df):
    print("\nGenerating visualizations...")
    # Create a directory for outputs if it doesn't exist
    output_dir = 'visualizations'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    # Set the style
    sns.set_theme(style="whitegrid")
    
    # Figure 1: Sales by Category (Bar Plot)
    plt.figure(figsize=(10, 6))
    category_sales = df.groupby('Category')['TotalSales'].sum().sort_values(ascending=False)
    sns.barplot(x=category_sales.index, y=category_sales.values, palette="viridis")
    plt.title('Total Sales by Category', fontsize=16)
    plt.xlabel('Category', fontsize=12)
    plt.ylabel('Total Sales ($)', fontsize=12)
    plt.tight_layout()
    plt.savefig(f'{output_dir}/sales_by_category.png')
    plt.close()
    
    # Figure 2: Price Distribution (Histogram)
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Price'], bins=20, kde=True, color='skyblue')
    plt.title('Distribution of Product Prices (After Outlier Capping)', fontsize=16)
    plt.xlabel('Price ($)', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.tight_layout()
    plt.savefig(f'{output_dir}/price_distribution.png')
    plt.close()
    
    # Figure 3: Sales Trend Over Time (Line Plot)
    plt.figure(figsize=(14, 6))
    # Convert Date to datetime if not already
    df['Date'] = pd.to_datetime(df['Date'])
    # Resample to monthly ('ME' for Month End)
    monthly_sales = df.set_index('Date').resample('ME')['TotalSales'].sum()
    sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker='o', linewidth=2, color='coral')
    plt.title('Monthly Sales Trend', fontsize=16)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Total Sales ($)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f'{output_dir}/monthly_sales_trend.png')
    plt.close()
    
    # Figure 4: Correlation Heatmap
    plt.figure(figsize=(8, 6))
    numeric_cols = df.select_dtypes(include=[np.number])
    corr = numeric_cols.corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
    plt.title('Correlation Heatmap of Numeric Features', fontsize=16)
    plt.tight_layout()
    plt.savefig(f'{output_dir}/correlation_heatmap.png')
    plt.close()

    print(f"Visualizations have been saved to the '{output_dir}' directory.")

if __name__ == "__main__":
    file_path = 'raw_sales_data.csv'
    
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found. Please run generate_data.py first.")
    else:
        print("Loading raw data...")
        df_raw = pd.read_csv(file_path)
        
        df_clean = clean_data(df_raw)
        
        # Save cleaned dataset
        df_clean.to_csv('cleaned_sales_data.csv', index=False)
        print("Cleaned dataset saved as 'cleaned_sales_data.csv'.")
        
        visualize_data(df_clean)
        print("Data processing and visualization complete!")
