from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        in_degree = [0 for _ in range(numCourses)]
        AL = [[] for _ in range(numCourses)]
        for pair in prerequisites:
            course, prereq = pair
            in_degree[course] += 1
            AL[prereq].append(course)
        ans = []
        queue = deque()
        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)
        while(queue):
            curr = queue.popleft()
            if in_degree[curr] == 0:
                ans.append(curr)
            else: 
                return []
            for course in AL[curr]:
                in_degree[course]-=1
                if in_degree[course] == 0:
                    queue.append(course)
        return ans if len(ans)==numCourses else []

