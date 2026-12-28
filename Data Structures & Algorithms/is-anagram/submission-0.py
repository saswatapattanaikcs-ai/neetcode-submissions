class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = {}
        for c in s :
            if c in letters:
                letters[c] += 1
            else:
                letters[c] = 1
        chars = {}
        for c in t:
            if c in chars:
                chars[c] += 1
            else:
                chars[c] = 1
        if chars == letters:
            return True
        return False