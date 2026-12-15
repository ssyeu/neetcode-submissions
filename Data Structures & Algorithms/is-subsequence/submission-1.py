class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        
        word = list(s)


        for letter in t:
            if word and letter == word[0]:
                del word[0]
        
        if not word:
            return True
        else:
            return False