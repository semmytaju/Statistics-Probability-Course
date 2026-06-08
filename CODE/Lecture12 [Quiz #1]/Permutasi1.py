# import package
from itertools import permutations

# define variables
orang1 = 'Semmy';
orang2 = 'Nani';
orang3 = 'Juan';
orang4 = 'Stelly';
orang5 = 'Buddy';

n_siswa = [orang1, orang2, orang3, orang4, orang5]
r_obj_observed = 2 # ketua dan bendahara

# library function
seq = permutations(n_siswa, r_obj_observed);

# get list events
lst_events = list(seq);

# show list
for event in lst_events:
    print(event);
    
# get all probability events
print("\nMax probability event: {0}".format(len(lst_events)));

