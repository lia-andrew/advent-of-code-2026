from z3 import Solver, Reals

def get(state, node):
  if res := state.get(node):
    return res

  coords = Reals(f"{node}_x {node}_y")
  state[node] = coords
  return coords

def parse_coords(text):
  return tuple(map(int, text.split(",")))

def add(x, y):
  return x[0] + y[0], x[1] + y[1]

def avg(x, y):
  return (x[0] + y[0]) / 2, (x[1] + y[1]) / 2

def construct(lines):
  solver = Solver()
  state = {}

  for line in lines:
    split = line.split()
    node = get(state, split[0])

    if split[2] == "at":
      target = parse_coords(split[3])
    elif split[2] == "between":
      target = avg(get(state, split[3]), get(state, split[5]))
    elif split[3] == "from":
      target = add(get(state, split[4]), parse_coords(split[2]))
    else:
      raise

    solver.add(node[0] == target[0], node[1] == target[1])

  return solver, state

with open("input/real/in7") as file:
  solver, state = construct(file)
  solver.check()
  model = solver.model()

  part1 = state["SHOVEL"]
  part2 = state["X"]
  
  print(model[part1[0]], model[part1[1]])
  print(model[part2[0]], model[part2[1]])