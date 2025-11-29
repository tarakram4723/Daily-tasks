import pandas as pd
import numpy as np
import argparse
import os
import seaborn as sns
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D



def read_data(file_path):
    """Read data from CSV or Excel file and return a DataFrame."""
    file_extension = os.path.splitext(file_path)[1].lower()

    if file_extension == '.csv':
        df = pd.read_csv(file_path)
    elif file_extension in ['.xls', '.xlsx']:
        df = pd.read_excel(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_extension}")
    
    return df
def detect_field_types(df):
    """Detect field types in the DataFrame and return numeric and categorical columns."""
    numeric_columns = df.select_dtypes(include=['number']).columns.tolist()
    categorical_columns = df.select_dtypes(exclude=['number']).columns.tolist()
    return numeric_columns, categorical_columns

def suggest_statistical_analysis(df):
    suggestions = {}

    for column in df.columns:
        col_data = df[column]
        col_name = column
        unique_values = col_data.nunique()
        dtype = col_data.dtype

        # Detecting if the column is categorical or numerical
        if pd.api.types.is_numeric_dtype(col_data):
            if unique_values == 2:
                suggestions[col_name] = "Binary Logistic Regression- Best Graph : Bar graph"
            elif unique_values < 10:
                suggestions[col_name] = "Chi-square test for independence - Best Graph : Bar graph"
            else:
                suggestions[col_name] = "Linear Regression or ANOVA - Best Graph : 3D Scatter"
        
        elif pd.api.types.is_categorical_dtype(col_data) or pd.api.types.is_object_dtype(col_data):
            if unique_values <= 10:
                suggestions[col_name] = "Categorical Analysis (e.g., Chi-square, Frequency Distribution) - Best Graph : Heat Map"
            else:
                suggestions[col_name] = "Factor Analysis, Cluster Analysis - Best Graph : 3D Scatter"

        elif pd.api.types.is_datetime64_any_dtype(col_data):
            suggestions[col_name] = "Time Series Analysis or Trend Analysis -Best Graph : 3D Scatter"
        
        # Special case: binary classification in categorical columns
        elif pd.api.types.is_bool_dtype(col_data):
            suggestions[col_name] = "Binary Logistic Regression - Best Graph : Bar graph"

        else:
            suggestions[col_name] = "Descriptive Statistics (e.g., Mean, Median, Mode) - Best Graph : Bar graph"

    return suggestions
'''
def load_data(file_path):
    # Detect file extension and load the appropriate format
    _, file_extension = os.path.splitext(file_path)

    if file_extension.lower() == '.csv':
        df = pd.read_csv(file_path)
    elif file_extension.lower() in ['.xls', '.xlsx']:
        df = pd.read_excel(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_extension}. Please provide a .csv or .xlsx file.")
    
    return df
'''
def generate_graphs(df):
    """Generate graphs for numeric and categorical columns."""
    numeric_columns, categorical_columns = detect_field_types(df)

    # Generate histograms for numeric columns
    for col in numeric_columns:
        plt.figure(figsize=(8, 6))
        sns.histplot(df[col].dropna(), kde=True, color='blue')
        plt.title(f'Histogram of {col}')
        plt.xlabel(col)
        plt.ylabel('Frequency')
        plt.grid(True)
        plt.tight_layout()
        plt.show()

    # Generate bar plots for categorical columns

    for col in categorical_columns:
        if df[col].nunique() < 20:  
            plt.figure(figsize=(10, 6))
            sns.countplot(y=df[col], data=df, palette='Set2')
            plt.title(f'Bar Plot of {col}')
            plt.ylabel(col)
            plt.xlabel('Count')
            plt.grid(True)
            plt.tight_layout()
            plt.show()
                
        if len(numeric_columns) >= 2:
           sns.scatterplot(x=df[numeric_columns[0]], y=df[numeric_columns[1]])
           plt.title(f'Scatter Plot: {numeric_columns[0]} vs {numeric_columns[1]}')
           plt.show()
            
        # Heatmap for correlation between numeric columns
        if len(numeric_columns) > 1:
           corr = df[numeric_columns].corr()
           sns.heatmap(corr, annot=True, cmap='coolwarm')
           plt.title('Correlation Heatmap')
           plt.show()
        if len(numeric_columns) >= 3:  
           fig = plt.figure(figsize=(10, 7))
           ax = fig.add_subplot(111, projection='3d')
           ax.scatter(df[numeric_columns[0]], df[numeric_columns[1]], df[numeric_columns[2]], c=df[numeric_columns[2]], cmap='viridis')
           ax.set_xlabel(numeric_columns[0])
           ax.set_ylabel(numeric_columns[1])
           ax.set_zlabel(numeric_columns[2])
           plt.title(f'3D Scatter Plot of {numeric_columns[2]}')
           plt.show()
def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description='Suggest statistical analysis for dataset columns.')
    parser.add_argument('datafile', type=str, help='Path to the dataset file (CSV or XLSX format)')
    args = parser.parse_args()
    df = read_data(args.datafile)

    # Load dataset from command-line argument
    try:
        df =pd.read_csv(args.datafile)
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
    analysis_suggestions = suggest_statistical_analysis(df)

    # Print suggestions
    for column, suggestion in analysis_suggestions.items():
        print(f"Column: {column}")
        print(f"Suggested Analysis: {suggestion}\n")
    generate_graphs(df)    

if __name__ == "__main__":
   
    main()
