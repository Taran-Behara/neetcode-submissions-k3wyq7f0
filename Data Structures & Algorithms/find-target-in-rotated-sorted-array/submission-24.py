class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            
            if nums[mid] >= nums[l]:
                #in left sorted portion
                if target < nums[l] or target > nums[mid]:
                    #search right sorted portion
                    l = mid + 1
                else:
                    #search left sorted portion
                    r = mid - 1
            else:
                #in right sorted portion
                if target > nums[r] or target < nums[mid]:
                    #search left sorted portion
                    r = mid - 1
                else:
                    #search right sorted portion
                    l = mid + 1
            
        

        return -1