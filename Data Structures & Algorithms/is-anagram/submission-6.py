class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # assuming strings are not just lower case and maybe contain spaces
        s = s.lower().replace(" ", "")
        t = t.lower().replace(" ", "")
        if len(s) != len(t):
            return False
        s_letters = {}
        t_letters = {}

        for i in range(len(s)):
            s_letters[s[i]] = s_letters.get(s[i], 0) + 1
            t_letters[t[i]] = t_letters.get(t[i], 0) + 1
        
        # Now we have two maps for both s and t

        for key in s_letters.keys():
            if s_letters.get(key) != t_letters.get(key):
                return False

        return True