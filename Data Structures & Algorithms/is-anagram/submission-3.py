class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = {}
        for c in s :
            if c in letters:
                letters[c] += 1
            else:
                letters[c] = 1
        for c in t:
            if c in letters:
                letters[c] -= 1
            else:
                return False
        for c in letters.values():
            if c != 0:
                    return False
        return True