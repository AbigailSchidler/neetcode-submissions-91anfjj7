class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # key: count arr, val is list of all strings that match anagram
        anagrams = {}
        # convert count array to tuple to make it a key
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            t_count = tuple(count)
            if t_count in anagrams:
                anagrams[t_count].append(s)
            else:
                anagrams[t_count] = [s]
        
        return list(anagrams.values())