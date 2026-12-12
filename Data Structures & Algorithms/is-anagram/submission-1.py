class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = {}
        b = {}
        for x in s:
            a[x] = a.get(x , 0) + 1 
        for y in t:
            b[y] = b.get(y, 0) + 1
        
        if a == b:
            return True 
        else:
            return False

            
            