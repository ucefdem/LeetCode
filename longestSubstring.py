class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        vLets = {}
        i=0
        j=0
        m=0
        for l in s :
            if l in vLets and vLets[l] >= i: i = vLets[l]
            j+=1
            vLets[l] = j
            if j-i > m: m = j-i
            print(i,j)
        if j-i>m : m=j-i
        return m