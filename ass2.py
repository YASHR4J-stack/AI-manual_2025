import heapq
import re
def split_sentences(text):
# Simple sentence tokenizer
sentences = re.split(r'(?<=[.!?])\s+', text.strip())
return [s.strip() for s in sentences if s.strip()]
def clean_sentence(sentence):
sentence = sentence.lower()
sentence = re.sub(r'[^a-z0-9\s]', '', sentence)
sentence = re.sub(r'\s+', ' ', sentence).strip()
return sentence
def levenshtein_distance(a, b):
n, m = len(a), len(b)
if n == 0: return m
if m == 0: return n
prev = list(range(m + 1))
for i in range(1, n + 1):
curr = [i] + [0] * m
for j in range(1, m + 1):
cost = 0 if a[i - 1] == b[j - 1] else 1
curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
prev = curr
return prev[m]
def sentence_distance(sa, sb):
return levenshtein_distance(sa.split(), sb.split())
def align_sentences(sentences1, sentences2, skip_cost=5):
norm1 = [clean_sentence(s) for s in sentences1]
norm2 = [clean_sentence(s) for s in sentences2]
n, m = len(norm1), len(norm2)
def heuristic(i, j):
return 0
start = (0, 0)
goal = (n, m)
frontier = [(0, 0, start, None, "start")]
came_from = {}
cost_so_far = {start: 0}
while frontier:
f, g, (i, j), parent, action = heapq.heappop(frontier)
if (i, j) in came_from:
continue
came_from[(i, j)] = (parent, action, g)
if (i, j) == goal:
break
if i < n and j < m:
new = (i + 1, j + 1)
new_g = g + sentence_distance(norm1[i], norm2[j])
if new not in cost_so_far or new_g < cost_so_far[new]:
cost_so_far[new] = new_g
heapq.heappush(frontier, (new_g + heuristic(*new), new_g, new, (i, j), f"align {i}->{j}"))
if i < n:
new = (i + 1, j)
new_g = g + skip_cost
if new not in cost_so_far or new_g < cost_so_far[new]:
cost_so_far[new] = new_g
heapq.heappush(frontier, (new_g + heuristic(*new), new_g, new, (i, j), f"skip1 {i}"))
if j < m:
new = (i, j + 1)
new_g = g + skip_cost
if new not in cost_so_far or new_g < cost_so_far[new]:
cost_so_far[new] = new_g
heapq.heappush(frontier, (new_g + heuristic(*new), new_g, new, (i, j), f"skip2 {j}"))
if goal not in came_from:
return None, float('inf')
path = []
node = goal
while node != start:
parent, action, g_val = came_from[node]
path.append((node, action, g_val))
node = parent
path.reverse()
aligned = []
i = j = 0
for (pos, act, g_val) in path:
pi, pj = pos
if pi == i + 1 and pj == j + 1:
aligned.append(('align', sentences1[i], sentences2[j], sentence_distance(clean_sentence(sentences1[i]), clean_sentence(sentences2[j]))))
i += 1
j += 1
elif pi == i + 1 and pj == j:
aligned.append(('skip1', sentences1[i], None, skip_cost))
i += 1
elif pi == i and pj == j + 1:
aligned.append(('skip2', None, sentences2[j], skip_cost))
j += 1
else:
i, j = pi, pj
total_cost = cost_so_far.get(goal, float('inf'))
return aligned, total_cost
# Example usage
if __name__ == "__main__":
doc1 = "This is a test. The quick brown fox jumps over the lazy dog. Sentence alignment is useful."
doc2 = "This is a test. The quick brown fox jumped over the lazy dog. Sentence alignment matters."
sentences1 = split_sentences(doc1)
sentences2 = split_sentences(doc2)
aligned, cost = align_sentences(sentences1, sentences2, skip_cost=5)
print("Aligned Sentences:")
for item in aligned:
print(item)
print("Total Cost:", cost)