class Solution:
    def isPalindrome(self, s: str) -> bool:
        sc = ''
        for x in s:
            if x.isalnum() == True:
                sc += x.lower()
        
        scc = sc[::-1]
        if sc == scc:
            return True
        else:
            return False
            
        

        