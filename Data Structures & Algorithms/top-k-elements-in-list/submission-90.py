class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        sorted_dict = dict(sorted(count.items(), key=lambda x:x[1], reverse=True))

        res = []
        for key in sorted_dict.keys():
            if len(res) == k:
                break
            res.append(key)
        return res

        # freq = [[] for _ in range(len(nums)+1)]
        # for num, cnt in count.items():
        #     freq[cnt].append(num)
        
        # res = []
        # for x in range(len(freq)-1, 0, -1):
        #     for n in freq[x]:
        #         if len(res) == k:
        #             break
        #         res.append(n)
        # return res

