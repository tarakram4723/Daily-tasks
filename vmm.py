import pandas as pd
import numpy as np
import argparse
import os
import matplotlib.pyplot as plt
import seaborn as sns

def load_data(file_path):
   
    _, file_extension = os.path.splitext(file_path)
    
    if file_extension.lower() == '.csv':
        df = pd.read_csv(file_path)
    elif file_extension.lower() in ['.xls', '.xlsx']:
        df = pd.read_excel(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_extension}. Please provide a .csv or .xlsx file.")
    
    return df

def suggest_analysis_and_visualization(df):
   
    suggestions = {}
    
    for col in df.columns:
        col_data = df[col]
        unique_values = col_data.nunique()
        dtype = col_data.dtype
        
        
        column_suggestions = {
            "Analysis": "",
            "Visualization": ""
        }
        if pd.api.types.is_numeric_dtype(col_data):
            if unique_values == 2:
                column_suggestions["Analysis"] = "Binary Logistic Regression"
                column_suggestions["Visualization"] = "Histogram"
            elif unique_values < 10:
                column_suggestions["Analysis"] = "Chi-square test for independence"
                column_suggestions["Visualization"] = "Bar chart"
            else:
                column_suggestions["Analysis"] = "Linear Regression or ANOVA"
                column_suggestions["Visualization"] = "Histogram, Boxplot, Scatter Plot"
        
        elif pd.api.types.is_categorical_dtype(col_data) or pd.api.types.is_object_dtype(col_data):
            if unique_values <= 10:
                column_suggestions["Analysis"] = "Categorical Analysis (e.g., Chi-square, Frequency Distribution)"
                column_suggestions["Visualization"] = "Bar chart, Pie chart"
            else:
                column_suggestions["Analysis"] = "Factor Analysis, Cluster Analysis"
                column_suggestions["Visualization"] = "Bar chart, Factor/Cluster Diagram"

        elif pd.api.types.is_datetime64_any_dtype(col_data):
            column_suggestions["Analysis"] = "Time Series Analysis or Trend Analysis"
            column_suggestions["Visualization"] = "Line plot, Time Series Plot"
        
        elif pd.api.types.is_bool_dtype(col_data):
            column_suggestions["Analysis"] = "Binary Logistic Regression"
            column_suggestions["Visualization"] = "Bar chart"

        else:
            column_suggestions["Analysis"] = "Descriptive Statistics (e.g., Mean, Median, Mode)"
            column_suggestions["Visualization"] = "Histogram, Pie chart"
        
        suggestions[col] = column_suggestions

    return suggestions

def create_visualizations(df):
   
    for col in df.columns:
        col_data = df[col]
        
        # Bar Chart for Categorical Data
        if pd.api.types.is_categorical_dtype(col_data) or pd.api.types.is_object_dtype(col_data):
            plt.figure(figsize=(10, 6))
            sns.countplot(y=col, data=df)
            plt.title(f'Bar Chart for {col}')
            plt.show()
        
        # Histogram for Numerical Data
        elif pd.api.types.is_numeric_dtype(col_data):
            plt.figure(figsize=(10, 6))
            sns.histplot(df[col], bins=20, kde=True)
            plt.title(f'Histogram for {col}')
            plt.show()

        # Line Plot for Date/Time Data
        elif pd.api.types.is_datetime64_any_dtype(col_data):
            plt.figure(figsize=(10, 6))
            sns.lineplot(x=df.index, y=df[col])
            plt.title(f'Line Plot for {col}')
            plt.show()

def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description='Suggest statistical analysis and visualizations for dataset columns.')
    parser.add_argument('datafile', type=str, help='Path to the dataset file (CSV or XLSX format)')
    args = parser.parse_args()

    # Load dataset from command-line argument
    try:
        df = load_data(args.datafile)
    except FileNotFoundError:
        print(f"Error: File '{args.datafile}' not found.")
        return
    except pd.errors.EmptyDataError:
        print(f"Error: File '{args.datafile}' is empty.")
        return
    except pd.errors.ParserError:
        print(f"Error: File '{args.datafile}' is not in a valid format.")
        return
    except ValueError as ve:
        print(ve)
        return

    # Get combined suggestions for analysis and visualization
    combined_suggestions = suggest_analysis_and_visualization(df)

    # Print suggestions for each column
    for column, suggestion in combined_suggestions.items():
        print(f"Column: {column}")
        print(f"Suggested Analysis: {suggestion['Analysis']}")
        print(f"Suggested Visualization: {suggestion['Visualization']}\n")

    # Create visualizations for each column
    create_visualizations(df)

if __name__ == "__main__":
    main()
