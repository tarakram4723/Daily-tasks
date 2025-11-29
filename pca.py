

import math 
#file_path = "customer_data.csv"
#data = pd.read_csv(file_path)

def mean_center_data(data):
    mean_center = []
    for i in range(len(data[0])):
        mean = sum(row[i] for row in data)/len(data)
        print(mean)
        print(mean_center.append(row[i]-mean for row in data))
        
    return list(zip(*mean_center))
def covariance_matrix(data):
    n = len(data[0])
    print(n)
    cv_matrix = [[0] *n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            #find the mean of each variable
            #subtract mean from each value
            #multiple the deviation for each pair of variable
            #sum the results and divide by n-1 to get the covariance of matrix
            
            cv_matrix[i][j] = sum(data[i][k] * data[j][k] for k in range(len(data[0]))) / (len(data[0])-1)
    return cv_matrix
'''
def covariance_matrix(data):
    N = len(data)
    cov_matrix = [[0] * N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            cov_matrix[i][j] = sum(data[i][k] * data[j][k] for k in range(len(data[0]))) / (len(data[0]) - 1)

    return cov_matrix

'''
def eigen_decomposition(matrix):
    # Simple power iteration method to find the largest eigenvalue and eigenvector
    n = len(matrix)
    eigenvector = [1] * n
    for _ in range(100):  # Iteration limit
        next_vector = [sum(matrix[i][j] * eigenvector[j] for j in range(n)) for i in range(n)]
        norm = math.sqrt(sum(x ** 2 for x in next_vector))
        eigenvector = [x / norm for x in next_vector]
    eigenvalue = sum(matrix[i][i] * eigenvector[i] for i in range(n))  # Approximate eigenvalue
    return eigenvalue, eigenvector

def PCA(data,no_component=1):
    mcd = mean_center_data(data)
    cvm = covariance_matrix(data)
    eeval,evec = eigen_decomposition(cvm)
    pd = [[sum(row[i]*evec[i] for i in range(len(row))) for row in data]]
    return pd[:no_component],cvm,evec

    
data=[[10,5],[5,2],[2,9],[7,5],[4,3],[3,5]]
rc,cm,mevec=PCA(data,no_component=1)
'''
m_mean = mean_center_data(data)
cvm = covariance_matrix(data)
eeval,evec = eigen_decomposition(cvm)
print(m_mean)
print("Covariance Matrix:")
'''
print("Principle Component")
for row in rc:
    print(row)
print("eigenvalues:")
print(mevec)

























'''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('cts.csv')
numeric_data = df.select_dtypes(include='number').columns

mean_centered_data = df - df.mean()

cov_matrix = np.cov(mean_centered_data.T)

eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)

sorted_indices = np.argsort(eigenvalues)[::-1]  
top_components = 2  
top_eigenvectors = eigenvectors[:, sorted_indices[:top_components]]

transformed_data = mean_centered_data.dot(top_eigenvectors)

plt.scatter(transformed_data.iloc[:, 0], transformed_data.iloc[:, 1], c='blue', edgecolor='k')
plt.title('PCA  (Top 2 Principal Components)')
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.grid(True)
plt.show()
'''
