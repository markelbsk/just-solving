"""
3530. Maximum Profit from Valid Topological Order in DAG
https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/

1. Backtracking

I knew from the beginning that I could probably use DP, but I wanted
to get a working brute-force solution first.

My first approach was to combine Kahn's algorithm with backtracking.
At each step, I tried every node with an indegree of zero and kept
the maximum profit.

It worked, but I was exploring every possible topological order.
In the worst case, that's n! permutations.

2. Dynamic Programming + Memoization

The next step was to implement memoization. The problem was that
I had too many parameters in my recursive function.

    rec(u, step, indegree, queue)

I needed to figure out what information was actually necessary
to solve each subproblem.

Processing nodes [0, 1] or [1, 0] might give me different profits,
but the maximum remaining profit is the same in both cases.

I only needed to know which nodes had been visited.

    rec(visited)

I could calculate the current step from the number of visited nodes
and check whether a node was available by looking at its parents.

    if u not in visited and parents[u].issubset(visited):

I used a frozenset to represent the visited nodes and a dictionary
to cache the results.

Time:  O(n² * 2^n)
Space: O(n * 2^n)

3. Bitmask DP

I submitted my solution to LeetCode and got a Time Limit Exceeded
for larger values of n.

At this point, I wasn't really sure how to optimize it further,
so I checked the first hint on LeetCode.

It suggested using dynamic programming with bitmasks.

I was already using DP, but I had never solved a problem using
bitmasks before, so I had to do some research online.

It turned out I already had the solution. I just needed a more
efficient way to represent the visited nodes and their prerequisites.

Instead of using a frozenset, I used an integer where each bit
represents a node. A bit is set to 1 if the node has been visited.

For example, {0, 2, 3} becomes 1101 in binary.

    1 << u                  Represent node u
    mask & (1 << u)         Check if u has been visited
    mask | (1 << u)         Mark u as visited
    mask.bit_count()        Count visited nodes
    (1 << n) - 1            All nodes visited

This allowed me to replace:

    if u not in visited and parents[u].issubset(visited):

with:

    if (mask & (1 << u)) == 0 and (parents[u] & mask) == parents[u]:

The recursive logic stayed exactly the same, but the set operations
were replaced with constant-time bitwise operations for this problem.

Time:  O(n * 2^n)
Space: O(2^n)

yepp! accepted!
"""

class Solution:
  def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

    parents = [0] * n
    for u, v in edges:
      parents[v] |= (1 << u)

    memo = {}

    def rec(mask):

      if mask in memo:
        return memo[mask]

      if mask == (1 << n) - 1: # 2**n - 1
        return 0

      step = mask.bit_count() + 1
      best = 0
      
      for u in range(n):
        if ((1 << u) & mask) == 0 and (parents[u] & mask) == parents[u]:
          best = max(best, score[u]* step + rec(mask | (1 << u))) # union of sets

      memo[mask] = best
      return memo[mask]

    return rec(0 << n)


s = Solution()


n = 3
edges = [[0, 1], [0, 2]]
score = [1, 6, 3]
print(s.maxProfit(n, edges, score))
        
n = 2
edges = [[0, 1]]
score = [2, 3]
print(s.maxProfit(n, edges, score))

