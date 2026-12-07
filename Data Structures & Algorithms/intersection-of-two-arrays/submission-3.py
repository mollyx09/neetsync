class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        #Brute Force
        seen = set()
        nums2Unique = set(nums2)
        for i in range(len(nums1)):
            if nums1[i] in nums2Unique:
                seen.add(nums1[i])

        return list(seen)
        