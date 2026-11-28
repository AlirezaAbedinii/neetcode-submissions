import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        total = sum(piles)
        mini = 1
        maxi = max(piles)
        current=maxi
        best = maxi
        while current != (mini+maxi)//2:
            current = (mini + maxi)//2    
            print(current)
            cand = sum([math.ceil(x/current) for x in piles])
            if cand <= h:
                maxi = current
                best = min(best, current)
            else:
                mini = current
            
            
        return best