from collections import defaultdict

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        mp = defaultdict(int)
        for s, e in intervals:
            mp[s] += 1
            mp[e] -= 1
        
        res = []
        current_interval = []
        counter = 0

        for k, v in sorted(mp.items()):
            if not current_interval:
                current_interval.append(k)

            counter += v
            if counter == 0:
                current_interval.append(k)
                res.append(current_interval)
                current_interval = []
            
        return res

            
	    
        
 