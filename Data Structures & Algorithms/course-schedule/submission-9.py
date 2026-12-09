from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # topological sort solution: 
        # adjacency list, add those without prereqs to a queue? 
        # keep subtracting 1 from all the courses with prereqs, check if they become 0 after processing, then add them. 
        # return True if number processed=numCourses. otherwise false? 


        adj_list = defaultdict(list)
        lib = [0] * numCourses

        for c, p in prerequisites: 
            adj_list[p].append(c)
            lib[c] += 1

        queue = deque([])
        for i, v in enumerate(lib):
            if v == 0:
                queue.append(i)

        num_processed = 0 
        while queue: 
            curr = queue.popleft()
            num_processed += 1
            for c in adj_list[curr]: 
                lib[c] -= 1
                if lib[c] == 0:
                    queue.append(c)
        return True if num_processed == numCourses else False

    # adj_list = {1: [0], 0: []} lib = {0: 1, 1: 0} queue = [1]

        # dfs approach: construct adjancency list
        # memo courses that are okay (empty list)
        # go through each course with a for loop and do dfs on each. 
        # adj_list = defaultdict(list)

        # for c, p in prerequisites:
        #     adj_list[c].append(p)    

        # visited = set()
        # def dfs(course):
        #     visited.add(course)
        #     if adj_list[course] == []:
        #         visited.remove(course)
        #         return True
            
        #     for pre in adj_list[course]:
        #         if pre in visited or not dfs(pre):
        #             return False
        #     adj_list[course] = []
        #     visited.remove(course)
        #     return True


        # for i in range(numCourses):
        #     if not dfs(i):
        #         return False
        
        # return True
        


