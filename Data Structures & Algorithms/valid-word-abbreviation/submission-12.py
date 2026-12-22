class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:


        w = 0
        a = 0

        while w < len(word) and a < len(abbr):
            if abbr[a].isdigit():
                num = 0
                numW = ""
                if abbr[a] == "0":
                    return False
                while a < len(abbr) and abbr[a].isdigit():
                    numW += abbr[a]
                    a += 1
                num = int(numW)
                w += num

            else:
                if word[w] != abbr[a]:
                    return False
                else:
                    w += 1
                    a += 1
        return w == len(word) and a == len(abbr)
                
