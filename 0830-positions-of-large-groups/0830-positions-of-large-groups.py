class Solution:
    def largeGroupPositions(self, s: str) -> list[list[int]]:
        answer=[]
        start=0
        for i in range(len(s)):
            if i==len(s)-1 or s[i]!=s[i+1]:
                if i-start +1>=3:
                    answer.append([start,i])
                start=i+1
        return answer