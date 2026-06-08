# import package
from itertools import combinations

# define variables
bus1 = 'Damri A'
bus2 = 'Damri B'
bus3 = 'Damri C'
bus4 = 'Damri D'
bus5 = 'Damri E'
bus6 = 'Damri F'

n_bus = [bus1, bus2, bus3, bus4, bus5, bus6]
k_obj_observed = 4

# library function
seq = combinations(n_bus, k_obj_observed);

# get list events
lst_events = list(seq);

# show list
for event in lst_events:
    print(event);
    
# get all probability events
print("\nMax probability event: {0}".format(len(lst_events)));

