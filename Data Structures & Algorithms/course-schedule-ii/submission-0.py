class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        graph = {}
        seen = set()
        completed = set()
        res = []

        for i in range(numCourses):
            graph[i] = []

        for course, pre in prerequisites:
            graph[course].append(pre)
        
        def dfs(course):

            if course in seen:
                return False
            if course in completed:
                return True
            
            seen.add(course)
            
            for pre in graph[course]:
                if dfs(pre) == False:
                    return False
            seen.remove(course)
            completed.add(course)
            res.append(course)

            return True
        
        for course in range(numCourses):
            if dfs(course) == False:
                return []
        
        return res


                
                
