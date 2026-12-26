import pandas as pd
import numpy as np
import os

def generate_messy_data(filename='raw_sales_data.csv'):
    np.random.seed(42)
    
    # Generate dates
    dates = pd.date_range(start='2023-01-01', periods=200, freq='D')
    
    # Generate base data
    data = {
        'Date': dates,
        'ProductID': np.random.choice(['P001', 'P002', 'P003', 'P004', 'P005'], size=200),
        'Quantity': np.random.randint(1, 20, size=200),
        'Price': np.random.uniform(10.0, 100.0, size=200),
        'CustomerAge': np.random.randint(18, 70, size=200),
        'Category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Toys'], size=200)
    }
    
    df = pd.DataFrame(data)
    
    # Introduce Missing Values (NaN)
    df.loc[np.random.choice(df.index, 15, replace=False), 'Quantity'] = np.nan
    df.loc[np.random.choice(df.index, 10, replace=False), 'Price'] = np.nan
    df.loc[np.random.choice(df.index, 20, replace=False), 'Category'] = np.nan
    
    # Introduce Duplicates
    duplicates = df.sample(10, random_state=42)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Introduce Outliers
    # Extremely high prices
    df.loc[np.random.choice(df.index, 5, replace=False), 'Price'] = np.random.uniform(500.0, 1000.0, size=5) 
    # Extremely high quantities
    df.loc[np.random.choice(df.index, 3, replace=False), 'Quantity'] = np.random.randint(100, 500, size=3) 
    # Impossible ages
    df.loc[np.random.choice(df.index, 4, replace=False), 'CustomerAge'] = np.random.randint(120, 150, size=4) 
    
    # Shuffle the dataset
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # Save to CSV
    df.to_csv(filename, index=False)
    print(f"Messy dataset generated and saved as '{filename}'.")

if __name__ == "__main__":
    generate_messy_data()
