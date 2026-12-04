def valid_substr(line, sub_len):
  labels = [""] * sub_len

  for i in range(len(line)):
    if line[i] == "?":
      continue

    j = i % sub_len
    if not labels[j]:
      labels[j] = line[i]
    elif labels[j] != line[i]:
      return False

  return True

def solve(line):
  for i in range(1, len(line)):
    if valid_substr(line, i):
      return i

  return len(line)

with open("input/real/in4") as file:
  lines = [line[:-1] for line in file.readlines()]
  print(sum(map(solve, lines))) # part 1
  print(solve("".join(lines))) # part 2