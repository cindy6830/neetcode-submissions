class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # create empty list to ad val in if it did not occur yet
        newList = []
        for num in nums:
            #if it doesn't occur add to list
            if num not in newList:
                newList.append(num)
            else:
                return True
        return False