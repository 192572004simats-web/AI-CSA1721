room = {'A': 'Dirty', 'B': 'Dirty'}
pos = 'A'
for i in ['A', 'B']:
    pos = i
    if room[pos] == 'Dirty':
        print("Clean", pos)
        room[pos] = 'Clean'
print("All Rooms Clean")
