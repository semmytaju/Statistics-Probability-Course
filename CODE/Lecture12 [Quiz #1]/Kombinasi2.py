# import package
from itertools import combinations

# define variables
Warna1 = 'Merah'
Warna2 = 'Kuning'
Warna3 = 'Biru'
Warna4 = 'Hijau'
Warna5 = 'Jingga'

n_color = [Warna1, Warna2, Warna3, Warna4, Warna5]
k_obj_observed = 2 # campuran 2 warna yang berbeda

# library function
seq = combinations(n_color, k_obj_observed);

# get list events
lst_events = list(seq);

# show list
for event in lst_events:
    print(event);
    
# get all probability events
print("\nMax probability event: {0}".format(len(lst_events)));

