class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        AL = [[] for _ in range(numCourses)]
        in_degree = [0 for i in range(numCourses)]
        for i in range(len(prerequisites)):
            course, prep = prerequisites[i]
            # AL[course].append(prep)
            AL[prep].append(course)
            in_degree[course] += 1
        
        ans = []
        queue = deque()
        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)
        
        while queue:
            curr = queue.popleft()
            ans.append(curr)
            for advancedCourse in AL[curr]:
                in_degree[advancedCourse] -= 1
                if in_degree[advancedCourse] == 0:
                    queue.append(advancedCourse)
        return len(ans) == numCourses
