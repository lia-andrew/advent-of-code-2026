from sys import setrecursionlimit

setrecursionlimit(5000)

def append(num, new):
  return (num * 10) + new

def mult(num, coef):
  return num * coef

def div(num, coef):
  return num // coef

def replace(num, old, new):
  return int(str(num).replace(str(old), str(new)))

def octal(num):
  val = 0
  coef = 1

  while num:
    quo, rem = divmod(num, 8)
    num = quo
    val += rem * coef
    coef *= 10

  return val

def pop(num):
  return num // 10

def parse(button):
  if len(button) == 3:
    return append, int(button[1])
  elif button[1] == "*":
    return mult, int(button[2])
  elif button[1] == "/":
    return div, int(button[2])
  elif button[2:4] == "->":
    return replace, button[1], button[4]
  elif button == "[oct]":
    return octal,
  elif button == "[bksp]":
    return pop,
  else:
    raise

def press(button, num):
  return button[0](num, *button[1:])

def safe_press(button, num):
  val = press(button, num)
  return val if val < 10000 else num

def dfs_p1(num, buttons, cache, depth):
  if depth:
    for button in buttons:
      val = press(button, num)
      cache.add(val)
      dfs_p1(val, buttons, cache, depth - 1)

def dfs_p2(num, buttons, cache):
  for button in buttons:
    val = safe_press(button, num)
    if val not in cache:
      cache.add(val)
      dfs_p2(val, buttons, cache)

with open("input/real/in5") as file:
  buttons = tuple(map(parse, file.readline().split()))
  dfs_p1(0, buttons, part1 := set(), 3)
  dfs_p2(0, buttons, part2 := set())
  print(sum(part1))
  print(sum(part2))