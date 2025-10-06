def goal(state):
return state == ['W', 'W', 'W', '_', 'E', 'E', 'E']
def next_states(state):
result = []
size = len(state)
for idx, r in enumerate(state):
if r == 'E':
if idx + 1 < size and state[idx + 1] == '_':
new = state[:]
new[idx], new[idx + 1] = new[idx + 1], new[idx]
result.append(new)
if idx + 2 < size and state[idx + 1] == 'W' and state[idx + 2] == '_':
new = state[:]
new[idx], new[idx + 2] = new[idx + 2], new[idx]
result.append(new)
elif r == 'W':
if idx - 1 >= 0 and state[idx - 1] == '_':
new = state[:]
new[idx], new[idx - 1] = new[idx - 1], new[idx]
result.append(new)
if idx - 2 >= 0 and state[idx - 1] == 'E' and state[idx - 2] == '_':
new = state[:]
new[idx], new[idx - 2] = new[idx - 2], new[idx]
result.append(new)
return result
def search(state, history, visited):
if goal(state):
return history
visited.add(tuple(state))
for nxt in next_states(state):
t_nxt = tuple(nxt)
if t_nxt not in visited:
result = search(nxt, history + [nxt], visited)
if result:
return result
visited.remove(tuple(state))
return None
start = ['E', 'E', 'E', '_', 'W', 'W', 'W']
path = search(start, [start], set())
if path:
print("Solution in", len(path) - 1, "steps:")
for p in path:
print(' '.join(p))
else:
print("No solution found.")