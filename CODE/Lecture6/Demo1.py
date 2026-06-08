# -*- coding: utf-8 -*-

# import packages
import matplotlib.pyplot as plt
  
# x axis values
x = [1,2,3]

# corresponding y axis values
y = [2,4,1]
  
# plot the points 
plt.plot(x, y)
  
# name the x axis
plt.xlabel('x - axis')

# name the y axis
plt.ylabel('y - axis')
  
# return title to the graph
plt.title('Exercise #1 (Line Chart)')
  
# function to show the plot
plt.show()
