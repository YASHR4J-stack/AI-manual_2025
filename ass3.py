import random
import time
import itertools
def generate_k_sat(num_vars, num_clauses, k=3, seed=None):
if seed is not None:
random.seed(seed)
clauses = []
for _ in range(num_clauses):
vars_in_clause = random.sample(range(1, num_vars + 1), k)
clause = [v if random.random() < 0.5 else -v for v in vars_in_clause]
clauses.append(clause)
return clauses
def evaluate_assignment(clauses, assignment):
satisfied_count = 0
unsatisfied_clauses = []
for clause in clauses:
clause_satisfied = any((assignment[abs(lit)] if lit > 0 else not assignment[abs(lit)]) for lit in clause)
if clause_satisfied:
satisfied_count += 1
else:
unsatisfied_clauses.append(clause)
return satisfied_count, unsatisfied_clauses
def random_assignment(num_vars):
return {i: random.choice([True, False]) for i in range(1, num_vars + 1)}
def hill_solver(clauses, num_vars, max_iterations=1000, restarts=5):
best_assignment = None
best_satisfied = -1
for _ in range(restarts):
assignment = random_assignment(num_vars)
satisfied, _ = evaluate_assignment(clauses, assignment)
if satisfied > best_satisfied:
best_satisfied, best_assignment = satisfied, assignment.copy()
for _ in range(max_iterations):
deltas = []
for var in range(1, num_vars + 1):
assignment[var] = not assignment[var]
score, _ = evaluate_assignment(clauses, assignment)
deltas.append((score, var))
assignment[var] = not assignment[var]
max_score, flip_var = max(deltas)
if max_score > satisfied:
assignment[flip_var] = not assignment[flip_var]
satisfied = max_score
if satisfied > best_satisfied:
best_satisfied, best_assignment = satisfied, assignment.copy()
if satisfied == len(clauses):
return True, assignment
else:
break
return best_satisfied == len(clauses), best_assignment
def beam_solver(clauses, num_vars, beam_width=3, max_iterations=500):
beam = [(evaluate_assignment(clauses, random_assignment(num_vars))[0], random_assignment(num_vars)) for _ in range(beam_width)]
for _ in range(max_iterations):
beam.sort(reverse=True, key=lambda x: x[0])
if beam[0][0] == len(clauses):
return True, beam[0][1]
candidates = []
for score, assign in beam:
for var in range(1, num_vars + 1):
new_assign = assign.copy()
new_assign[var] = not new_assign[var]
s, _ = evaluate_assignment(clauses, new_assign)
candidates.append((s, new_assign))
unique_candidates = {}
for s, a in sorted(candidates, key=lambda x: -x[0]):
key = tuple(sorted(v for v, val in a.items() if val))
if key not in unique_candidates:
unique_candidates[key] = (s, a)
if len(unique_candidates) >= beam_width:
break
beam = list(unique_candidates.values())
best = max(beam, key=lambda x: x[0])
return best[0] == len(clauses), best[1]
def vnd_solver(clauses, num_vars, max_iterations=1000):
assignment = random_assignment(num_vars)
satisfied, _ = evaluate_assignment(clauses, assignment)
if satisfied == len(clauses):
return True, assignment
for _ in range(max_iterations):
improved = False
for k in [1, 2, 3]:
combos = list(itertools.combinations(range(1, num_vars + 1), k))
if len(combos) > 200:
combos = random.sample(combos, 200)
best_local_score = satisfied
best_local_assignment = None
for combo in combos:
new_assign = assignment.copy()
for var in combo:
new_assign[var] = not new_assign[var]
s, _ = evaluate_assignment(clauses, new_assign)
if s > best_local_score:
best_local_score = s
best_local_assignment = new_assign.copy()
if s == len(clauses):
return True, new_assign
if best_local_assignment:
assignment = best_local_assignment
satisfied = best_local_score
improved = True
break
if not improved:
break
return satisfied == len(clauses), assignment
def run_experiments(instances, num_vars, methods):
results = {name: {'solved': 0, 'total': len(instances), 'times': []} for name in methods}
for clauses in instances:
for name, func in methods.items():
start_time = time.time()
solved, _ = func(clauses, num_vars)
elapsed = time.time() - start_time
results[name]['times'].append(elapsed)
if solved:
results[name]['solved'] += 1
summary = {}
for name, data in results.items():
summary[name] = {
'success_rate': data['solved'] / data['total'],
'average_time': sum(data['times']) / len(data['times'])
}
return summary
def example_experiment():
random.seed(42)
n_vars = 20
n_clauses = 90
instances = [generate_k_sat(n_vars, n_clauses, seed=i) for i in range(5)]
methods = {
'hill': lambda c, n: hill_solver(c, n, max_iterations=200, restarts=5),
'beam3': lambda c, n: beam_solver(c, n, beam_width=3, max_iterations=200),
'beam4': lambda c, n: beam_solver(c, n, beam_width=4, max_iterations=200),
'vnd': lambda c, n: vnd_solver(c, n, max_iterations=200)
}
return run_experiments(instances, n_vars, methods)
if __name__ == "__main__":
print("Experiment summary:", example_experiment())
