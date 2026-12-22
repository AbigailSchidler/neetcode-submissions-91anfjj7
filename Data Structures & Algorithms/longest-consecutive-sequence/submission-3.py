class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sequence = sorted(list(set(nums)))
        print(sequence)
        if len(sequence) < 2:
            return len(sequence)
        length = 0
        l, r = 0, 1
        while r < len(sequence):
            if sequence[r] != sequence[r-1] + 1:
                length = max(length, r - l)
                l = r
            r += 1
        print(r)
        length = max(length, r - l)
        return length