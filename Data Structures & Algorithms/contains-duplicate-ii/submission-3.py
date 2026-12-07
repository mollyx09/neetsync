class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        #Optimal 
        seen = {}
        for i in range(len(nums)):
            if nums[i] in seen:
                if (i - seen[nums[i]] <= k):
                    return True
            seen[nums[i]] = i

        return False 


        
        
        
        #Brute Force
        """
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    if abs(i - j) <= k:
                        return True

        return False
        """
        