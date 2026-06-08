# -*- coding: utf-8 -*-

# 1 - import python library
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# 2 - read dataset
PATH = "D:/UNKLAB CLASSES/UNKLAB TEACHING/CLASS/Statistics & Probability/CODE/Lecture25/Demo1/";
df = pd.read_csv(PATH+'products.csv', usecols=['Rata-rata Suhu Ruangan', 'Jumlah Cacat'])

# 3 - view info in data
# Independent variabel (x) is "Rata-rata Suhu Ruangan".
# Dependent variabel (y) is "Jumlah Cacat".
df.head()

# check total column in data (2 columns, 30 rows)
df.shape

# view data info total data, tipe data, memory usage, etc.
df.info()

# view statistical description of data
df.describe()

# 4 - check and handle missing values
df.isnull().sum()

# 5 - Exploratory Data Analysis (EDA) to find new insights in data.
# univariate analysis (view distribusi in Rata-rata Suhu Ruangan)
f = plt.figure(figsize=(12,4))
f.add_subplot(1,2,1)
df['Rata-rata Suhu Ruangan'].plot(kind='kde')
f.add_subplot(1,2,2)
plt.boxplot(df['Rata-rata Suhu Ruangan'])
plt.show()

# univariate analysis (view distribusi dari Jumlah Cacat)
f = plt.figure(figsize=(12,4))
f.add_subplot(1,2,1)
df['Jumlah Cacat'].plot(kind='kde', c='g')
f.add_subplot(1,2,2)
plt.boxplot(df['Jumlah Cacat'])
plt.show()

# bivariate analysis (Rata-rata Suhu Ruangan and Jumlah Cacat using scatter plot)
plt.scatter(df['Rata-rata Suhu Ruangan'], df['Jumlah Cacat'])
plt.xlabel('Rata-rata Suhu Ruangan')
plt.ylabel('Jumlah Cacat')
plt.title('Scatter Plot "Rata-rata Suhu Ruangan" vs "Jumlah Cacat"')
plt.show()

# find corralation value from Rata-rata Suhu Ruangan and Jumlah Cacat.
df.corr()

# 6 - Generate Model [Simple Linear Regression]

# 6a - create variabel x (input) and y (output).
x = df['Rata-rata Suhu Ruangan'].values.reshape(-1, 1)
y = df['Jumlah Cacat'].values.reshape(-1, 1)

# 6b - equal data to training
x_train = x;
y_train = y;

# 6c - create object of linear regresi
lin_reg = LinearRegression()

# 6d - training the model using training data
lin_reg.fit(x_train, y_train)

# 6e - find slope/koefisien (b) value and intercept (a) value
var_constant = lin_reg.intercept_ # constant or intercept or memotong
var_coefficient = lin_reg.coef_ # slope or coefficient or kemiringan

print("Constant (a): {0}".format(var_constant));
print("Coefficient Regression (b): {0}".format(var_coefficient));

# 7 - visualize Regression Line using data testing.
y_predicted = lin_reg.predict(x_train)
plt.scatter(x_train, y_train)
plt.plot(x_train, y_predicted, c='r') # draw line
plt.xlabel('Rata-rata Suhu Ruangan')
plt.ylabel('Jumlah Cacat')
plt.title('"Rata-rata Suhu Ruangan" vs "Jumlah Cacat"')

# 8 - predict "Jumlah Cacat" dari "Rata-rata Suhu Ruangan" 30, 32, and 34.
lin_reg.predict([[30]])
lin_reg.predict([[32]])
lin_reg.predict([[34]])
