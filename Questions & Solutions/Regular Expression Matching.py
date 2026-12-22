"""
Use top-down DP where dfs(i, j) answers whether s[i:] matches p[j:], memoized with @cache so each (i, j) pair is solved once.
Base case: when the pattern is used up (j == m), it matches only if the string is also used up (i == n).
Compute first = whether s[i] matches p[j], which is true when i is in bounds and p[j] is either the same character or ".".
If the next pattern character is "*", the current character plus the star can do one of two things:
  1. Match zero copies: skip both with dfs(i, j + 2), which works even when first is false.
  2. Match one more copy: only if first is true, consume s[i] but stay on the same pattern spot with dfs(i + 1, j), since the star can keep repeating.
Otherwise there is no star, so the characters must match and both pointers move forward: first and dfs(i + 1, j + 1).
The answer is dfs(0, 0), the whole string against the whole pattern.
O(n * m) time since there are n * m states with O(1) work each, and O(n * m) space for the cache and recursion.
"""

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        n, m = len(s), len(p)

        @cache
        def dfs(i, j):
            if j == m:
                return i == n

            first = i < n and p[j] in (s[i], ".")

            if j + 1 < m and p[j + 1] == "*":
                return dfs(i, j + 2) or (first and dfs(i + 1, j))

            return first and dfs(i + 1, j + 1)

        return dfs(0, 0)