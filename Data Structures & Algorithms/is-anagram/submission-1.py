class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # same number -> dict
        # key = letter and value = num of times

        ds = {}
        dt = {}

        for char in s:
            ds[char] = ds.get(char, 0) + 1
        
        for char in t:
            dt[char] = dt.get(char, 0) + 1

        return True if ds == dt else False