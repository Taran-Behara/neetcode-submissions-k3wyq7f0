class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def works(piles, rate, h):
            hours = 0
            for num in piles:
                hours += math.ceil(num / rate)
            
            return hours <= h
        
        l = 1
        r = max(piles)
        res = r
        while l <= r and r > 0:
            index = (l + r) // 2
            if works(piles, index, h):
                res = min(index, res)
                r = index - 1
            else:
                l = index + 1

        return res

        