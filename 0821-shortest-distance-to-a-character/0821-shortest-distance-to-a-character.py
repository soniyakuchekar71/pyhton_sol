class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        answer=[]
        for i in range(len(s)):
            distance=float('inf')
            for j in range(len(s)):
                if s[j]==c:
                     distance=min(distance,abs(i-j))
            answer.append(distance)
        return answer