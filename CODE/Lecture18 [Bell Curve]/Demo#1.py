# -*- coding: utf-8 -*-
"""
    Created: Wed Oct 13 12:26:55 2021
    @author: SWT
    @desc  : Standard Normal Distribution Plot (Mean = 0, STD = 1)
"""
# import packages
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# SND - Standard Normal Distribution (mean = 0 and standard deviation = 1)
var_mean = 0
var_std = 1
snd = stats.norm(var_mean, var_std)

# generate 100 random values between -5, 5
x = np.linspace(-5, 5, 100)

# Plot standard normal distribution for different values of random variable
# falling in the range -5, 5
plt.figure(figsize=(7.5,7.5)) # figure size
plt.plot(x, snd.pdf(x)) # Probability density function
plt.xlim(-5, 5)
plt.title('Normal Distribution', fontsize='15')
plt.xlabel('Values of Random Variable X', fontsize='15')
plt.ylabel('Probability', fontsize='15')
plt.show()