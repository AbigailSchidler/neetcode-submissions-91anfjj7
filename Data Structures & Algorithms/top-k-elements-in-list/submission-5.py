class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        # sorted keys sliced by k (sort by values)
        return list(dict(sorted(count.items(), key=lambda item: item[1], reverse=True)).keys())[:k]