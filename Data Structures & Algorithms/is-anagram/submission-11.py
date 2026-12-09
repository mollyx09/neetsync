class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dicts = {}
        dictt = {}
        
        for ch in s:
            dicts[ch] = dicts.get(ch, 0) + 1

        for ch in t:
            dictt[ch] = dictt.get(ch, 0) + 1

        return dicts == dictt