# sales-data-cleaning
Cleaning and visualizing a messy synthetic sales dataset with Python and pandas.

# Sales Data Cleaning and Visualization

A Python project that generates a deliberately messy sales dataset, cleans it and visualizes the results. The data is synthetic.

## What it does

- Generates sales records with missing values, duplicate rows and outliers
- Removes duplicates
- Fills missing numbers with the median and missing categories with the mode
- Caps price and quantity outliers using the IQR method
- Replaces ages above 100 with the median age
- Adds a `TotalSales` column
- Creates four charts: sales by category, price distribution, monthly sales trend and a correlation heatmap

## How to run

```bash
pip install "pandas>=2.2" numpy matplotlib seaborn
python generate_data.py
python process_and_visualize.py
```

## Output

- `raw_sales_data.csv`: the messy dataset
- `cleaned_sales_data.csv`: the cleaned dataset
- `visualizations/`: the four charts
