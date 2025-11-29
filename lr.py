import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA


def analyze_dataset(file_path):

    if file_path.endswith(".csv"):
        data = pd.read_csv(file_path)
    elif file_path.endswith(".xlsx"):
        data = pd.read_excel(file_path)
    else:
        raise ValueError("What part of CSV/XLSX files only dont you understand ?")
    
    print("Regression Analysis")
    data1 = data.select_dtypes(include='number')
    X=data[['age']]
    Y=data[['spending']]
    x=data['age']
    y=data['spending']
    linear_regression2(x,y)
   
    X_train, X_test,Y_train, Y_test = train_test_split(X,Y,test_size=0.2)
    model=LinearRegression()
    model.fit(X_train,Y_train)
    print("Model co-efficients:",model.coef_)
    print("Model Intercept:",model.intercept_)
    
def linear_regression2(x, y):
    # Ensure x and y have the same length
    if len(x) != len(y):
        raise ValueError("The length of x and y must be the same.")
    
    # Number of data points
    N = len(x)
    
    # Calculate the sums
    sum_x = sum(x)
    sum_y = sum(y)
    sum_xy = sum(x[i] * y[i] for i in range(N))
    sum_x_squared = sum(x[i] ** 2 for i in range(N))
    
    # Calculate slope (m)
    m = (N * sum_xy - sum_x * sum_y) / (N * sum_x_squared - sum_x ** 2)
    
    # Calculate intercept (b)
    b = (sum_y - m * sum_x) / N
    
    return m, b

    # Example usage
    x = data['age']
    y = data['spending']
    m, b = linear_regression2(x, y)
    print(f"Slope (m): {m}")
    print(f"Intercept (b): {b}")

        
if __name__== "__main__":
    file_path= input("Enter the file name you want me to look at (CSV/Excel ONLY):")
    analyze_dataset(file_path)
