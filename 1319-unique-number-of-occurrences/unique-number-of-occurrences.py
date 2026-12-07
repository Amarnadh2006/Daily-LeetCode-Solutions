class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        temp = []
        a = set(arr)
        for x in a:
            b = arr.count(x)
            if b not in temp:
                temp.append(b)
            else:
                return False
        return True