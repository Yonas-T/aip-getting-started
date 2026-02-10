from collections import deque
import math

class Main:
    def __init__(self):
        self.board = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]
        self.graph = {
            0: [1],
            1: [2],
            2: [3],
            3: [0]
        }
    
    # 1. Longest Increasing Subsequence
    def longest_increasing_subsequence(self, nums):
        tails = [nums[0]]
        
        for num in nums[1:]:
            if num > tails[-1]:
                tails.append(num)
            else:
                left, right = 0, len(tails) - 1
                while left < right:
                    mid = (left + right) // 2
                    if tails[mid] < num:
                        left = mid + 1
                    else:
                        right = mid
                tails[left] = num
        
        return len(tails)

    # 2. Solve Sudoku
    def solve_sudoku(self, board):
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        
        for i in range(9):
            for j in range(9):
                if board[i][j] != 0:
                    num = board[i][j]
                    box_idx = (i // 3) * 3 + (j // 3)
                    if num in rows[i] or num in cols[j] or num in boxes[box_idx]:
                        return False 
                    rows[i].add(num)
                    cols[j].add(num)
                    boxes[box_idx].add(num)
    
        def backtrack():
            for i in range(9):
                for j in range(9):
                    if board[i][j] == 0:
                        box_idx = (i // 3) * 3 + (j // 3)
                        for num in range(1, 10):
                            if num not in rows[i] and num not in cols[j] and num not in boxes[box_idx]:
                                board[i][j] = num
                                rows[i].add(num)
                                cols[j].add(num)
                                boxes[box_idx].add(num)
                                
                                if backtrack():
                                    return True
                                
                                board[i][j] = 0
                                rows[i].remove(num)
                                cols[j].remove(num)
                                boxes[box_idx].remove(num)
                        return False 
            return True
        
        return backtrack()

    # 3. N-Queens Problem
    def solve_n_queens(self, n):
        if n <= 0:
            return []
    
        solutions = []
        
        cols_used = [False] * n
        left_diag_used = [False] * (2 * n - 1)
        right_diag_used = [False] * (2 * n - 1)
        
        def solve_n_queens_backtrack(row, placement):
            if row == n:
                solutions.append(placement[:])
                return
            for col in range(n):
                left_idx = row - col + n - 1
                right_idx = row + col
                if not cols_used[col] and not left_diag_used[left_idx] and not right_diag_used[right_idx]:
                    # Place queen
                    placement[row] = col
                    cols_used[col] = True
                    left_diag_used[left_idx] = True
                    right_diag_used[right_idx] = True

                    solve_n_queens_backtrack(row + 1, placement)

                    cols_used[col] = False
                    left_diag_used[left_idx] = False
                    right_diag_used[right_idx] = False
        
        solve_n_queens_backtrack(0, [-1] * n)
        return solutions

    # 4. Word Ladder
    def word_ladder(self, beginWord: str, endWord: str, wordList: list[str]) -> list[str]:
        
        if beginWord == endWord:
            return [beginWord]
        
        wordSet = set(wordList)
        if endWord not in wordSet:
            return []
        
        M = len(beginWord)
        visited = set([beginWord])
        queue = deque([beginWord])
        parent = {beginWord: None}
        found = False
        
        while queue and not found:
            current_level_size = len(queue)
            for _ in range(current_level_size):
                word = queue.popleft()
                if word == endWord:
                    found = True
                    break
                for i in range(M):
                    for c in 'abcdefghijklmnopqrstuvwxyz':
                        new_word = word[:i] + c + word[i+1:]
                        if new_word in wordSet and new_word not in visited:
                            visited.add(new_word)
                            queue.append(new_word)
                            parent[new_word] = word
        
        if not found:
            return []
        
        path = []
        current = endWord
        while current is not None:
            path.append(current)
            current = parent.get(current)
        path.reverse()
        return path

    # 5. Find the Median of Two Sorted Arrays
    def find_median_sorted_arrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        n, m = len(nums1), len(nums2)
        total = n + m
        low, high = 0, n
        
        while low <= high:
            i = (low + high) // 2
            j = (total + 1) // 2 - i
            
            left1 = nums1[i - 1] if i > 0 else -math.inf
            right1 = nums1[i] if i < n else math.inf
            left2 = nums2[j - 1] if j > 0 else -math.inf
            right2 = nums2[j] if j < m else math.inf
            
            if left1 <= right2 and left2 <= right1:
                if total % 2 == 0:
                    return (max(left1, left2) + min(right1, right2)) / 2
                else:
                    return max(left1, left2)
            elif left1 > right2:
                high = i - 1
            else:
                low = i + 1
        
        raise ValueError("Input arrays are not sorted")

    # 6. Graph Cyclic Detection (Directed Graph)
    def has_cycle(self, graph):
        if not graph:
            return False
        
        visited = {node: 0 for node in graph}
        
        def dfs(node):
            visited[node] = 1
            for neighbor in graph.get(node, []):
                if visited.get(neighbor, 0) == 1:
                    return True
                if visited.get(neighbor, 0) == 0:
                    if dfs(neighbor):
                        return True
            visited[node] = 2
            return False
        
        for node in list(visited.keys()):
            if visited[node] == 0:
                if dfs(node):
                    return True
        return False

    def main(self):
        # 1. Longest Increasing Subsequence
        print(self.longest_increasing_subsequence([10, 22, 9, 33, 21, 50, 41, 60, 80]))

        # 2. Solve Sudoku
        print(self.solve_sudoku(self.board))

        # 3. N-Queens Problem
        print(self.solve_n_queens(4))

        # 4. Word Ladder
        print(self.word_ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]))

        # 5. Find the Median of Two Sorted Arrays
        print(self.find_median_sorted_arrays([1, 3], [2]))

        # 6. Graph Cyclic Detection (Directed Graph)
        print(self.has_cycle(self.graph))


if __name__ == "__main__":
    main = Main()
    main.main()