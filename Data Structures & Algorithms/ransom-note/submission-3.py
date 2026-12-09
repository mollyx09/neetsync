class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        dict1 = {}
        dict2 = {}
        for ch in ransomNote:
            dict1[ch] = dict1.get(ch, 0) + 1
        
        for ch in magazine:
            dict2[ch] = dict2.get(ch, 0) + 1

        for ch, c in dict1.items():
            if dict2.get(ch,0) < c:
                return False
        return True
        