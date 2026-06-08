# -*- coding: utf-8 -*-

"""
    @created: Mon Aug 30 20:03:25 2021
    @author : Semmy W. Taju
    @desc   : Draw a venn diagram
"""

# import package
import matplotlib.pyplot as plt
from matplotlib_venn import venn2

# set values
set1 = set(['A', 'B', 'C', 'D', 'G', 'H'])
set2 = set(['B', 'C', 'D', 'E', 'K'])

# # draw venn diagram
venn = venn2([set1, set2], 
             set_labels=('Group A', 'Group B'),
             set_colors=("orange", "blue"),
             alpha=0.7)

# get label by id
venn.get_label_by_id('100').set_text('\n'.join(set1-set2))
venn.get_label_by_id('110').set_text('\n'.join(set1&set2))
venn.get_label_by_id('010').set_text('\n'.join(set2-set1))


# assign title to venn diagram
plt.title("Test Venn Diagram")  
plt.show()