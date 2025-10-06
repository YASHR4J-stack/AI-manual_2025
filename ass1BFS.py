def goal_reached(state):
return state == ['W', 'W', 'W', '_', 'E', 'E', 'E']
def possible_moves(state):
moves_list = []
size = len(state)
for index, rabbit in enumerate(state):
if rabbit == 'E':
if index + 1 < size and state[index + 1] == '_':
new_state = state[:]
new_state[index], new_state[index + 1] = new_state[index + 1], new_state[index]
moves_list.append(new_state)
if index + 2 < size and state[index + 1] == 'W' and state[index + 2] == '_':
new_state = state[:]
new_state[index], new_state[index + 2] = new_state[index + 2], new_state[index]
moves_list.append(new_state)
elif rabbit == 'W':
if index - 1 >= 0 and state[index - 1] == '_':
new_state = state[:]
new_state[index], new_state[index - 1] = new_state[index - 1], new_state[index]
moves_list.append(new_state)
if index - 2 >= 0 and state[index - 1] == 'E' and state[index - 2] == '_':
new_state = state[:]
new_state[index], new_state[index - 2] = new_state[index - 2], new_state[index]
moves_list.append(new_state)
return moves_list
def find_solution(start_state):
queue = deque([(start_state, [start_state])])
visited = set()
visited.add(tuple(start_state))
while queue:
current_state, path = queue.popleft()
if goal_reached(current_state):
return path
for next_state in possible_moves(current_state):
t_state = tuple(next_state)
if t_state not in visited:
visited.add(t_state)
queue.append((next_state, path + [next_state]))
return None
start_state = ['E', 'E', 'E', '_', 'W', 'W', 'W']
solution_path = find_solution(start_state)
if solution_path:
print(f"Solution found in {len(solution_path) - 1} moves:\n")
for step in solution_path:
print(' '.join(step))
else:
print("No solution exists.")