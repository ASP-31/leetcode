# Course Schedule
# Problem: https://leetcode.com/problems/longest-subsequence-repeated-k-times/
# Difficulty: Easy
# Language: python3


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        # Step 1: Build adjacency list
        # If course b is a prerequisite for course a,
        # create a directed edge b -> a.
        adj = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            adj[b].append(a)

        # Step 2: Track the DFS state of each course
        # 0 = Not visited
        # 1 = Currently visiting (in the current DFS path)
        # 2 = Completely visited (all neighbors processed)
        visited = [0] * numCourses

        def dfs(node):

            # If we reach a node that is already in the
            # current DFS path, a cycle exists.
            if visited[node] == 1:
                return False

            # If the node is completely processed,
            # no need to explore it again.
            if visited[node] == 2:
                return True

            # Mark the current node as being visited.
            visited[node] = 1

            # Explore all courses that depend on this course.
            for neigh in adj[node]:

                # If any neighbor leads to a cycle,
                # we cannot finish all courses.
                if not dfs(neigh):
                    return False

            # All neighbors are processed successfully.
            # Mark this node as completely visited.
            visited[node] = 2

            return True

        # Step 3: Run DFS for every unvisited course.
        # This ensures disconnected components are also checked.
        for i in range(numCourses):
            if not dfs(i):
                return False

        # No cycle found, so all courses can be completed.
        return True
