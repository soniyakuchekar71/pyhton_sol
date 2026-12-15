class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels="aeiou"
        window=0
        for i in range (k):
            if s[i]in vowels:
                window+=1
        ans=window

        for i in range(k,len(s)):
            if s[i]in vowels:
                window+=1
            if s[i-k]in vowels:
                window-=1
            ans=max(window,ans)
        return ans

