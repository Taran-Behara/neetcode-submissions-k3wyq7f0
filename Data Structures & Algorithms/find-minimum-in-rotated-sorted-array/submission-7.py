class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        res = float("infinity")
        if nums[l] < nums[r]:
            return nums[l]
        while l <= r:
            mid = (l + r) // 2
            res = min(nums[mid], res)

            if nums[mid] >= nums[0]:
                #in left sorted portion so search right
                l = mid + 1
            else:
                #in right sorted portion so search left
                r = mid - 1
        
        return res