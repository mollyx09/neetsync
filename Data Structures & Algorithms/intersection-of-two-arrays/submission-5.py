class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        #Optimal Force
        
        seen = set()
        nums2Unique = set(nums2)
        for i in range(len(nums1)):
            if nums1[i] in nums2Unique:
                seen.add(nums1[i])

        return list(seen)
        

        #Brute Force
        """
        seen = set()
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if nums1[i] == nums2[j]:
                    seen.add(nums1[i])
                    break
        
        return list(seen)
        """
        