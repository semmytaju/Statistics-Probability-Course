# -*- coding: utf-8 -*-
"""
    Created: Wed Oct 13 12:26:55 2021
    @author: SWT
    @desc  : Create Normal Distribution from data
"""
# import packages
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Python program to get average of a list
def get_average(lst):
    return sum(lst) / len(lst)

# Python program to get Standard deviation (std) of list
def get_std(lst):
    mean = sum(lst) / len(lst)
    variance = sum([((x - mean) ** 2) for x in lst]) / len(lst)
    std = variance ** 0.5
    return std;

# initialize list
midterm_score = [30,35,37,40,45,50,60,66,67,68,69,70,75,76,77,77,78,89,99,100]

# SND - Standard Normal Distribution (mean = 0 and standard deviation = 1)
var_mean = get_average(midterm_score);
var_std = get_std(midterm_score);

# calculate Z scores
z_scores = [((stu_score-var_mean)/var_std) for stu_score in midterm_score]

# view average and std
print("Average: {0}".format(var_mean));
print("Standard deviation: {0}".format(var_std));

# create Standard Normal Distribution 
snd = stats.norm(var_mean, var_std)

# plot standard normal distribution
plt.figure(figsize=(7.5, 7.5)) # figure size
plt.plot(z_scores, snd.pdf(midterm_score)) # Probability density function
#plt.xlim(-5, 5)
plt.title('Normal Distribution (Student Midterm Scores)', fontsize='15')
plt.xlabel('Z scores', fontsize='15')
plt.ylabel('Probability Density', fontsize='15')
plt.show()