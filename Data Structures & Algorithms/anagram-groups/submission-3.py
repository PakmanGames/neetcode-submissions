class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {} # O(n) space
        for string in strs: # O(n)
            sortedStr = "".join(sorted(string)) # O(klogk) where k is the length of the string
            if sortedStr in groups: # O(1) look up time
                groups[sortedStr].append(string)
            else:
                groups[sortedStr] = [string]
        
        return list(groups.values())
        # Final time is O(nklogk) where n is the len of strs and k is length of strings in strs
        # Final space is O(nk) where n is the groups max size, and k is max len of a string