> **How to use this page:** for each daily DSA problem, first name the **pattern**, then use the template. Practising 2 problems a day beats cramming. Do them **by hand**, try for 30 minutes, then read a solution and **re-write it from memory** the next day.

## Big-O in one table

| Complexity | Feels like | Example |
|---|---|---|
| O(1) | instant | hash map lookup, array index |
| O(log n) | halving | binary search |
| O(n) | one pass | scan a list |
| O(n log n) | sorting | `sorted()` |
| O(n²) | nested loops | compare every pair |
| O(2ⁿ) | all subsets | brute-force backtracking |

Rule of thumb for input size n: n ≤ 20 → exponential is okay · n ≤ 10⁴ → O(n²) okay · n ≤ 10⁶ → need O(n) or O(n log n).

## The process for every problem

1. Restate, ask clarifying questions, try a tiny example.
2. Brute force first. State its complexity.
3. Ask: **what repeated work can I remove?** Which pattern below fits?
4. Code it. Test with the example, empty input, one edge case.

## Patterns

### 1. Hashing (hash map / set): "have I seen this?"
Use for lookups, counting, duplicates, pairs that sum to a target.

```python
def two_sum(nums, target):
    seen = {}                              # value -> index
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
```
O(n) time, O(n) space (vs O(n²) brute force).

### 2. Two pointers: sorted arrays, pairs, palindromes
```python
def is_palindrome(s):
    l, r = 0, len(s) - 1
    while l < r:
        if s[l] != s[r]: return False
        l += 1; r -= 1
    return True
```
Also: pair sum in a sorted array (move left up if sum too small, right down if too big).

### 3. Sliding window: longest/shortest **contiguous** subarray or substring
```python
def longest_unique_substring(s):
    seen, left, best = set(), 0, 0
    for right, ch in enumerate(s):
        while ch in seen:                  # shrink until valid again
            seen.remove(s[left]); left += 1
        seen.add(ch)
        best = max(best, right - left + 1)
    return best
```

### 4. Stack: matching, "next greater", undo
```python
def valid_parentheses(s):
    pairs, stack = {")": "(", "]": "[", "}": "{"}, []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]: return False
        else:
            stack.append(ch)
    return not stack
```

### 5. Binary search: sorted data, or "find the smallest value that works"
```python
def binary_search(a, target):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target: return mid
        if a[mid] < target: lo = mid + 1
        else: hi = mid - 1
    return -1
```
Powerful variant: binary search on the **answer** (for example the minimum speed/capacity that satisfies a condition).

### 6. Linked list: pointer manipulation
```python
def reverse(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev
```
Tricks: **slow/fast pointers** (find the middle, detect a cycle), a **dummy head** node.

### 7. Trees: recursion, BFS (level by level), DFS
```python
def max_depth(root):                      # DFS
    if not root: return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

from collections import deque
def level_order(root):                    # BFS with a queue
    if not root: return []
    out, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        out.append(level)
    return out
```
Think: "what do I need from the left and right subtrees?"

### 8. Heap / priority queue: top-k, "smallest/largest so far"
```python
import heapq
def top_k_frequent(nums, k):
    from collections import Counter
    return [x for x, _ in heapq.nlargest(k, Counter(nums).items(), key=lambda p: p[1])]
```
Python's `heapq` is a **min**-heap. O(log n) push/pop.

### 9. Graphs: BFS (shortest path, unweighted), DFS (explore, connected components)
```python
def num_islands(grid):
    rows, cols, count = len(grid), len(grid[0]), 0
    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != "1": return
        grid[r][c] = "0"                   # mark visited
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)): dfs(r+dr, c+dc)
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1; dfs(r, c)
    return count
```
Represent graphs as an **adjacency list** (`dict[node] -> list[neighbours]`). Always track **visited**. **Topological sort** orders tasks with dependencies. **Union-find** answers "are these connected?".

### 10. Backtracking: generate all subsets/permutations/combinations
```python
def subsets(nums):
    out = []
    def go(i, path):
        if i == len(nums): out.append(path[:]); return
        go(i + 1, path)                    # skip nums[i]
        path.append(nums[i]); go(i + 1, path); path.pop()   # take it, then undo
    go(0, [])
    return out
```
Template: **choose → explore → un-choose.**

### 11. Dynamic programming: overlapping subproblems
Recognize it: "count the ways", "minimum cost", "can you reach...". Steps: define the **state**, the **recurrence**, the **base case**; then memoize (top-down) or build a table (bottom-up).

```python
def rob(nums):                             # house robber: can't take adjacent houses
    take, skip = 0, 0
    for n in nums:
        take, skip = skip + n, max(take, skip)
    return max(take, skip)

def climb_stairs(n):                       # 1 or 2 steps at a time
    a, b = 1, 1
    for _ in range(n - 1): a, b = b, a + b
    return b
```

### 12. Intervals and greedy: sort first
```python
def merge_intervals(intervals):
    out = []
    for start, end in sorted(intervals):
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)    # overlaps: extend
        else:
            out.append([start, end])
    return out
```
**Greedy** = make the locally best choice each time. It works only when you can argue it never hurts the final answer.

### 13. Tries: prefix search
A tree where each edge is a character. Fast "words starting with…" and autocomplete. Each node holds `children` (dict) and an `is_end` flag.

## Which pattern? Quick map

| Clue in the problem | Try |
|---|---|
| "Pair/duplicate/count/anagram" | Hashing |
| Sorted array, two ends | Two pointers |
| "Longest/shortest subarray/substring…" | Sliding window |
| Brackets, "next greater element" | Stack |
| Sorted, or "minimum that satisfies" | Binary search |
| "Top k", "k-th largest" | Heap |
| Grid, network, dependencies | Graph BFS/DFS |
| "All combinations/permutations" | Backtracking |
| "Number of ways", "minimum cost" | Dynamic programming |
| Ranges that may overlap | Sort + intervals |
| Prefix, autocomplete | Trie |

## Suggested order (matches the daily plan)

Arrays & hashing → two pointers → sliding window → stack → binary search → linked list → trees → heap → graphs (×2) → 1-D DP → backtracking → intervals & greedy → tries → timed mixed sets.
