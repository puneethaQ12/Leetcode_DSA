1.Find Words That Can Be Formed by Characters

from collections import Counter

def countCharacters(words, chars):
    chars_count = Counter(chars)
    total = 0
    
    for word in words:
        word_count = Counter(word)
        if all(word_count[c] <= chars_count[c] for c in word_count):
            total += len(word)
    return total
	
	
	
	


2.Word Search
def exist(board, word):
    rows, cols = len(board), len(board[0])

    def dfs(r, c, i):
        if i == len(word): return True
        if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != word[i]:
            return False

        temp = board[r][c]
        board[r][c] = "#"  # mark visited

        found = (dfs(r+1, c, i+1) or dfs(r-1, c, i+1) or
                 dfs(r, c+1, i+1) or dfs(r, c-1, i+1))

        board[r][c] = temp  # backtrack
        return found

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0): return True
    return False
	
	
	

3.Longest Increasing Subsequence
def lengthOfLIS(nums):
    n = len(nums)
    dp = [1]*n

    for i in range(n):
        for j in range(i):
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)




3.Maximal Square
def maximalSquare(matrix):
    if not matrix: return 0
    rows, cols = len(matrix), len(matrix[0])
    dp = [[0]*(cols+1) for _ in range(rows+1)]
    max_side = 0

    for i in range(1, rows+1):
        for j in range(1, cols+1):
            if matrix[i-1][j-1] == '1':
                dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                max_side = max(max_side, dp[i][j])
    return max_side ** 2


4.3Sum Smaller
def threeSumSmaller(nums, target):
    nums.sort()
    count = 0
    for i in range(len(nums)-2):
        l, r = i+1, len(nums)-1
        while l < r:
            if nums[i] + nums[l] + nums[r] < target:
                count += (r - l)
                l += 1
            else:
                r -= 1
    return count


5.Asteroid Collision
def asteroidCollision(asteroids):
    stack = []
    for a in asteroids:
        while stack and a < 0 < stack[-1]:
            if stack[-1] < -a:
                stack.pop()
                continue
            elif stack[-1] == -a:
                stack.pop()
            break
        else:
            stack.append(a)
    return stack



6.. Rotting Oranges 
Tags: BFS, Matrix
from collections import deque

def orangesRotting(grid):
    rows, cols = len(grid), len(grid[0])
    q = deque()
    fresh = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c, 0))
            elif grid[r][c] == 1:
                fresh += 1

    time = 0
    directions = [(1,0),(-1,0),(0,1),(0,-1)]
    while q:
        r, c, time = q.popleft()
        for dr, dc in directions:
            nr, nc = r+dr, c+dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                q.append((nr, nc, time+1))

    return time if fresh == 0 else -1



7.Zigzag Conversion
def convert(s, numRows):
    if numRows == 1 or numRows >= len(s):
        return s
    rows = [''] * numRows
    i, step = 0, 1
    for ch in s:
        rows[i] += ch
        if i == 0:
            step = 1
        elif i == numRows - 1:
            step = -1
        i += step
    return ''.join(rows)


8.Smallest String With Swaps
from collections import defaultdict

def smallestStringWithSwaps(s, pairs):
    graph = defaultdict(list)
    for a, b in pairs:
        graph[a].append(b)
        graph[b].append(a)

    visited = set()
    s = list(s)

    def dfs(node, indices):
        visited.add(node)
        indices.append(node)
        for nei in graph[node]:
            if nei not in visited:
                dfs(nei, indices)

    for i in range(len(s)):
        if i not in visited:
            indices = []
            dfs(i, indices)
            chars = sorted(s[j] for j in indices)
            for j, c in zip(sorted(indices), chars):
                s[j] = c
    return ''.join(s)
	
	
9.Maximum Number of Events That Can Be Attended

Tags: Greedy, Heap
import heapq

def maxEvents(events):
    events.sort()
    i, n = 0, len(events)
    heap = []
    day, res = 0, 0
    last_day = max(e[1] for e in events)

    for day in range(1, last_day + 1):
        while i < n and events[i][0] == day:
            heapq.heappush(heap, events[i][1])
            i += 1
        while heap and heap[0] < day:
            heapq.heappop(heap)
        if heap:
            heapq.heappop(heap)
            res += 1
    return res

