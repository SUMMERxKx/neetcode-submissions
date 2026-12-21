class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        graph = {}
        seen = set()
        completed = set()

        for i in range(numCourses):
            graph[i] = []

        for course , pre in prerequisites:
            graph[course].append(pre)

        def dfs(course):

            if course in completed:
                return True
            if course in seen:
                return False
            if course == []:
                return True
            
            seen.add(course)

            for pre in graph[course]:
                if dfs(pre) == False:
                    return False
            
            seen.remove(course)
            completed.add(course)

            return True
        
        for course in range(numCourses):
            if dfs(course) == False:
                return False
        return True

        
            

        