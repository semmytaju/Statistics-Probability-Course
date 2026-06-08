# -*- coding: utf-8 -*-

# import python library
import pandas as pd
from scipy import stats
import pylab
from scipy.stats import kstest, shapiro, normaltest, anderson

# read dataset (training & testing data)
path = "D:/UNKLAB CLASSES/UNKLAB TEACHING/CLASS/Statistics & Probability/CODE/Lecture27/";
df_train = pd.read_csv(path+'products.csv', usecols=['Rata-rata Suhu Ruangan', 'Jumlah Cacat'])

# ================================================================================
# Uji Normalitas dengan Q-Q Plot
# ================================================================================
# Q-Q Plot
stats.probplot(df_train['Rata-rata Suhu Ruangan'], dist="norm", plot=pylab)
stats.probplot(df_train['Jumlah Cacat'], dist="norm", plot=pylab)
#pylab.show()

# ================================================================================
# Tes Normalitas Statistik dengan menggunakan :
# 1. Uji Kolmogorov-Smirnov (kstest) 
# 2. Uji Shapiro-Wilk (shapiro)
# 3. Uji D'Agostino and Pearson's (normaltest)
# 4. Uji Anderson-Darling (anderson)
# ================================================================================
alpha = 0.05;
stat_1, pvalue_1 = kstest(df_train['Rata-rata Suhu Ruangan'], 'norm', alternative='greater')
stat_2, pvalue_2 = shapiro(df_train['Rata-rata Suhu Ruangan'])
stat_3, pvalue_3 = normaltest(df_train['Rata-rata Suhu Ruangan']) 
result = anderson(df_train['Rata-rata Suhu Ruangan'])

print("Kolmogorov-Smirnov Test:");
if pvalue_1 < alpha:
    print('H0: data tidak sesuai dengan distribusi normal.', '\n')
elif pvalue_1 > alpha:
    print('Ha: data sesuai dengan distribusi normal.', '\n')

print("Shapiro-Wilk Test:");
if pvalue_2 < alpha:
    print('H0: data tidak sesuai dengan distribusi normal.', '\n')
elif pvalue_2 > alpha:
    print('Ha: data sesuai dengan distribusi normal.', '\n')

print("D'Agostino and Pearson's Test:");
if pvalue_3 < alpha:
    print('H0: data tidak sesuai dengan distribusi normal.', '\n')
elif pvalue_3 > alpha:
    print('Ha: data sesuai dengan distribusi normal.', '\n')

print("Anderson-Darling (anderson) Test:");
print('Statistic: %.3f' % result.statistic)
for i in range(len(result.critical_values)):
    sl, cv = result.significance_level[i], result.critical_values[i]
    if result.statistic < result.critical_values[i]:
        print('%.3f: %.3f, Ha: data sesuai dengan distribusi normal.' % (sl, cv))
    else:
        print('%.3f: %.3f, H0: data tidak sesuai dengan distribusi normal.' % (sl, cv))











