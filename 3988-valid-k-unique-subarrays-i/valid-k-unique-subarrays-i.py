class Solution:
    def validSubarrays(self, nums: list[int], k: int, queries: list[list[int]]) -> list[bool]:
        # 1. sort queries by Mo's Algorithm
        n = len(nums)
        block = int(n ** 0.5)
        ql = len(queries)

        iqueries = [[0, 0, 0] for _ in range(ql)]

        for i in range(ql):
            iqueries[i][0] = queries[i][0]
            iqueries[i][1] = queries[i][1]
            iqueries[i][2] = i

        iqueries.sort(
            key=lambda q: (q[0] // block, q[1])
        )

        ans = [False] * ql

        # 2. for first query update distinct, fre, odd
        L = 0
        R = -1

        distinct = 0
        odd = 0

        maxElement = self.findMax(nums)
        frequencies = [0] * (maxElement + 1)

        for iQ in iqueries:
            l = iQ[0]
            r = iQ[1]
            index = iQ[2]

            if L > l:
                # expanding means adding (towards Left)
                while L > l:
                    L -= 1
                    frequencies[nums[L]] += 1

                    if frequencies[nums[L]] == 1:
                        distinct += 1

                    if frequencies[nums[L]] % 2 == 1:
                        odd += 1
                    else:
                        odd -= 1

            if R < r:
                # I have to add Elements (towards right)
                while R < r:
                    R += 1
                    frequencies[nums[R]] += 1

                    if frequencies[nums[R]] == 1:
                        distinct += 1

                    if frequencies[nums[R]] % 2 == 1:
                        odd += 1
                    else:
                        odd -= 1

            if L < l:
                # I have to remove Elements (towards right)
                while L < l:
                    frequencies[nums[L]] -= 1

                    if frequencies[nums[L]] == 0:
                        distinct -= 1

                    if frequencies[nums[L]] % 2 == 0:
                        odd -= 1
                    else:
                        odd += 1

                    L += 1

            if R > r:
                # shrinking means removing (towards left)
                while r < R:
                    frequencies[nums[R]] -= 1

                    if frequencies[nums[R]] % 2 == 1:
                        odd += 1
                    else:
                        odd -= 1

                    if frequencies[nums[R]] == 0:
                        distinct -= 1

                    R -= 1

            if distinct == k and odd == 0:
                ans[index] = True

        return ans

    def findMax(self, nums: list[int]) -> int:
        maxElement = 0

        for num in nums:
            maxElement = max(maxElement, num)

        return maxElement