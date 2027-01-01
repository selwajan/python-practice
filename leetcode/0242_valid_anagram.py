class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic = {}
        dic2 = {}
        for i in s:
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] += 1
        for i in t:
            if i not in dic2:
                dic2[i] = 1
            else:
                dic2[i] += 1
        if dic == dic2:
            return True
        return False
