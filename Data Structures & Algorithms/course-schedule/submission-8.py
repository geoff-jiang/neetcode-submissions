class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # dfs approach: construct adjancency list
        # memo courses that are okay (empty list)
        # go through each course with a for loop and do dfs on each. 


        

        adj_list = defaultdict(list)

        for c, p in prerequisites:
            adj_list[c].append(p)    

        visited = set()
        def dfs(course):
            visited.add(course)
            if adj_list[course] == []:
                visited.remove(course)
                return True
            
            for pre in adj_list[course]:
                if pre in visited or not dfs(pre):
                    return False
            adj_list[course] = []
            visited.remove(course)
            return True


        for i in range(numCourses):
            if not dfs(i):
                return False
        
        return True
        


