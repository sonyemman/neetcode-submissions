class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            runningSum = 0
            for digit in str(n): 
                sq = int(digit) * int(digit) 
                runningSum = runningSum + sq 
            n = runningSum
            
        
        if n == 1: return True

        return False