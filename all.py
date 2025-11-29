import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from mpl_toolkits.mplot3d import Axes3D


def load_data(file_path):
    """
    Loads the dataset from a CSV file and returns a DataFrame.
    """
    df = pd.read_csv(file_path)
    return df

def suggest_analysis_and_visualization(df):
    """
    Provides simple analysis and visualization suggestions for each column in the dataset.
    """
    suggestions = {}
    
    for col in df.columns:
        col_data = df[col]
        
        column_suggestions = {
            "Analysis": "",
            "Visualization": ""
        }

        if pd.api.types.is_numeric_dtype(col_data):
            column_suggestions["Analysis"] = "Descriptive Statistics"
            column_suggestions["Visualization"] = "Histogram, 3D Scatter Plot"
        
        elif pd.api.types.is_categorical_dtype(col_data) or pd.api.types.is_object_dtype(col_data):
            column_suggestions["Analysis"] = "Frequency Distribution"
            column_suggestions["Visualization"] = "Bar chart"
        
        suggestions[col] = column_suggestions

    return suggestions

def create_visualizations(df):
    """
    Create visualizations for each column in the dataset.
    """
    for col in df.columns:
        col_data = df[col]
        
        # Bar Chart for Categorical Data
        if isinstance(col_data.dtype, pd.CategoricalDtype) or pd.api.types.is_object_dtype(col_data):
            plt.figure(figsize=(8, 4))
            sns.countplot(y=col, data=df)
            plt.title(f'Bar Chart for {col}')
            plt.show()
        
        # Histogram for Numerical Data
        elif pd.api.types.is_numeric_dtype(col_data):
            plt.figure(figsize=(8, 4))
            sns.histplot(df[col], bins=10, kde=True)
            plt.title(f'Histogram for {col}')
            plt.show()

            # 3D Scatter Plot if there are at least two numerical columns
            numeric_cols = df.select_dtypes(include=[float, int]).columns
            if len(numeric_cols) >= 3:
                fig = plt.figure(figsize=(8, 6))
                ax = fig.add_subplot(111, projection='3d')
                ax.scatter(df[numeric_cols[0]], df[numeric_cols[1]], df[numeric_cols[2]], c='r', marker='o')
                ax.set_xlabel(numeric_cols[0])
                ax.set_ylabel(numeric_cols[1])
                ax.set_zlabel(numeric_cols[2])
                plt.title('3D Scatter Plot')
                plt.show()

def main(file_path):
    # Load dataset
    df = load_data(file_path)

    # Get suggestions for analysis and visualization
    combined_suggestions = suggest_analysis_and_visualization(df)

    # Print suggestions for each column
    for column, suggestion in combined_suggestions.items():
        print(f"Column: {column}")
        print(f"Suggested Analysis: {suggestion['Analysis']}")
        print(f"Suggested Visualization: {suggestion['Visualization']}\n")

    # Create visualizations for each column
    create_visualizations(df)

if __name__ == "__main__":
   
    file_path = 'Hotel.csv' 
    main(file_path)
