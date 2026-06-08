# import package
from itertools import permutations

# define variables
siswa1 = 'A'
siswa2 = 'B'
siswa3 = 'C'
siswa4 = 'D'
siswa5 = 'E'
n_siswa = [siswa1, siswa2, siswa3, siswa4, siswa5]
r_obj_observed = 3

# library function
seq = permutations(n_siswa, r_obj_observed);

# get list events
lst_events = list(seq);

# show list
for event in lst_events:
    print(event);
    
# get all probability events
print("\nMax probability event: {0}".format(len(lst_events)));

