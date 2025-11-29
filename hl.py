import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.colors import ListedColormap

df = pd.read_csv('hotel.csv')

x = df['n_adults']
y = df['avg_room_price']

plt.scatter(x, y)
plt.xlabel('number of adults')
plt.ylabel('average price')
plt.show()

x = df['week_nights']
y = df['avg_room_price']

plt.scatter(x, y)
plt.xlabel('weekday nights spent')
plt.ylabel('average price')
plt.show()

x = df['weekend_nights']
y = df['avg_room_price']

plt.scatter(x, y)
plt.xlabel('weekend nights spent')
plt.ylabel('average price')
plt.show()

