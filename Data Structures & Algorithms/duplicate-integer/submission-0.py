class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums2 = set(nums)
        print(nums2)
        if len(nums) == len(nums2):
            return False
        else:
            return True