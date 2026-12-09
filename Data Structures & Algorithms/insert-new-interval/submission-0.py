
# keep going until the new interval start is less than another interval start? 
# then go one back (use index?) to see if it's overlapping. 
# overlapping means if the start of interval 1 <= end interval 2 and >= start of interval 2
# or end of interval 1 >= start of interval 2 and <= end of interval 2
# if overlapping, merge all overlapping intervals, then insert and return? or make a new copy
# 

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(intervals)):
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            else: 
                newInterval = [
                    min(newInterval[0], intervals[i][0]),
                    max(newInterval[1], intervals[i][1])
                ]
        res.append(newInterval)
        return res

