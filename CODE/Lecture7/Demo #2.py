# -*- coding: utf-8 -*-

"""
    @created: Mon Aug 30 20:03:25 2021
    @author : Semmy W. Taju
    @desc   : Draw a venn diagram
"""

# import package
from matplotlib_venn import venn2, venn2_circles
from matplotlib import pyplot as plt
  
# draw venn diagram
venn2(subsets=(50, 10, 7), 
      set_labels=('Group A', 'Group B'),
      set_colors=("orange", "blue"), 
      alpha=0.7)
  
# add outline
venn2_circles(subsets=(50, 10, 7), 
              linestyle="dashed", 
              linewidth=2)
  
# assign title to venn diagram
plt.title("Test Venn Diagram")  
plt.show()