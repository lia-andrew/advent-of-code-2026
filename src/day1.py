from collections import Counter

product = lambda x, y, z: x * y * z
fst = lambda x: x[0]

with open("input/real/in1") as file:
  order = Counter(int(x) for x in file.readlines()).most_common()
  print(product(*map(fst, order[:3]))) #part 1
  print(product(*map(fst, order[-3:]))) #part 2