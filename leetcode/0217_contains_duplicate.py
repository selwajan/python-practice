class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        dic = {}
        for i in nums:
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] += 1
            if dic[i] == 2:
                return True
        return False
