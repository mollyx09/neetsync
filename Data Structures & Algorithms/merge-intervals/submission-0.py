class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sortedIntervals = sorted(intervals, key=lambda item:item[0])
        result = [sortedIntervals[0]]

        for i in range(1, (len(sortedIntervals))):
            current = sortedIntervals[i]

            if current[0] <= result[-1][1]:
                result[-1][1] = max(result[-1][1], current[1])
            else:
                result.append(current) 

        return result
        