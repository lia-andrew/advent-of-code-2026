from math import sqrt, dist
from collections import defaultdict

def parse(lines):
  assocs = defaultdict(list)

  for line in lines:
    hyphen = line.index("-")
    key = int(line[0:hyphen])
    for val in map(int, line[hyphen+1:].split(",")):
      assocs[key].append(val)
      assocs[val].append(key)

  return assocs

def construct_and_find(assocs):
  side = int(sqrt(len(assocs)))
  corner = next(node for node in assocs if len(assocs[node]) == 2)
  grid = [[0 for _ in range(side)] for _ in range(side)]
  grid[0][0] = corner
  visited = {corner}
  desired = (1, 2, 3, 2026)
  idxs = {}

  idx = 1
  curr = corner
  while idx != side:
    curr = next(neighbor for neighbor in assocs[curr] if neighbor not in visited and len(assocs[neighbor]) != 4)
    grid[0][idx] = curr
    visited.add(curr)
    idx += 1

    if curr in desired:
      idxs[curr] = (0, idx)

  for row in range(1, side):
    for col in range(side):
      curr = next(neighbor for neighbor in assocs[grid[row - 1][col]] if neighbor not in visited)
      grid[row][col] = curr
      visited.add(curr)

      if curr in desired:
        idxs[curr] = (row, col)

  return grid, idxs, side

def trilaterate(distances): # wtf is Cramer's rule
  a = -36 # 2 * (x2 - x1)
  b = 58 # 2 * (y2 - y1)
  c = (distances[0] ** 2) - (distances[1] ** 2) + 1213 # dist1^2 - dist2^2 + x2^2 - x1^2 + y2^2 - y1^2

  d = 18 # 2 * (x3 - x1)
  e = 10 # 2 * (y3 - y1)
  f = (distances[0] ** 2) - (distances[2] ** 2) + 1252 # dist1^2 - dist3^2 + x3^2 - x1^2 + y3^2 - y1^2

  determinant = a * e - b * d
  return (c * e - b * f) / determinant, (a * f - c * d) / determinant

with open("input/real/in6") as file:
  grid, idxs, side = construct_and_find(parse(file.readlines()))

  mid = side // 2
  target = idxs[2026]
  distances = dist(idxs[1], target), dist(idxs[2], target), dist(idxs[3], target)

  print(grid[mid][mid]) # part 1
  print(trilaterate(distances)) # part 2