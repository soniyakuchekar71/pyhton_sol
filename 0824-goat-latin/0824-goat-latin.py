class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        words=sentence.split()
        answer=[]
        vowels='aeiouAEIOU'
        for i, word in enumerate (words,start=1):
            if word[0]in vowels:
                word=word+"ma"
            else:
                word=word[1:]+word[0]+"ma"
            word=word+("a"*i)
            answer.append(word)
        return " ".join(answer)


