from collections import Counter

lookup = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
dist = lambda curr, new: 6 - (curr - new) % 6

with open("input/real/in2") as file:
  curr = 0
  total = 0

  for c in file.readline():
    total += dist(curr, lookup[c])
    curr = lookup[c]

  print(total) # part 1


with open("input/real/in2") as file:
  counter = Counter(file.readline())
  curr = 0
  total = 0

  while counter:
    new = max(counter.keys(), key=lambda x: dist(curr, lookup[x]))
    total += dist(curr, lookup[new]) + 6 * (counter[new] - 1)
    curr = lookup[new]
    counter.pop(new)

  print(total) # part 2