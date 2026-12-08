class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #Optimizing
        if not nums:
            return 0

        numsSet = set(nums)
        longest = 0
        for num in numsSet:
            if num - 1 not in numsSet:
                length = 1
                while num + length in numsSet:
                    length += 1
                longest = max(longest, length)

        return longest    
            
        
        #Brute force
        """
        if not nums:
            return 0

        longest = 1
        for i in range(len(nums)):
            current = nums[i] + 1
            count = 1
            while current in nums:
                current += 1
                count += 1
            longest = max(longest, count)

        return longest
        """