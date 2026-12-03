with open("input/real/in3") as file:
  trees = set()
  for row, line in enumerate(file.readlines()):
    for col, c in enumerate(line):
      if c == "#":
        trees.add((row, col))

  part1 = 0
  part2 = 0 
  for r1, c1 in trees:
    for r2, c2 in trees:
      if r1 < r2 and c1 < c2:
        rdiff = r2 - r1
        cdiff = c2 - c1

        if rdiff == cdiff and (r1, c2) in trees and (r2, c1) in trees:
          part1 += 1

        if (r1 + cdiff, c1 - rdiff) in trees and (r2 + cdiff, c2 - rdiff) in trees:
          part2 += 1

  print(part1)
  print(part1 + part2)