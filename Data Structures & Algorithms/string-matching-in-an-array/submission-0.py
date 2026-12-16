class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
    
        answer = []

        for word in words:
            x = 0
            temp = 0
            while x < len(words):
                if word in words[x]:
                    temp += 1
                x += 1
            if temp >= 2:
                answer.append(word)
        return answer