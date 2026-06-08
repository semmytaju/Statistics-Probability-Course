# -*- coding: utf-8 -*-

"""
    @created: Mon Aug 30 20:03:25 2021
    @author : Semmy W. Taju
    @desc   : Draw a venn diagram
"""

# import package
from matplotlib_venn import venn2_unweighted 
from matplotlib import pyplot as plt
  
# draw venn diagram
venn2_unweighted(subsets = (50, 10, 7), # himpunan
                 set_labels = ('Group A', 'Group B'), # label
                 set_colors=("orange", "blue"), # color
                 alpha=0.7)