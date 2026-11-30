class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def works(piles, rate, h):
            hours = 0
            for num in piles:
                hours += math.ceil(num / rate)
            
            return hours <= h
        
        l = 1
        r = max(piles)
        print(works(piles, 2, h))
        res = r
        while l <= r and r > 0:
            index = (l + r) // 2
            print(l)
            print(r)
            print(index)
            if works(piles, index, h):
                res = min(index, res)
                r = index - 1
            else:
                l = index + 1
            print(res)
            print()

        return res

        