from collections import deque


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_n = [0] * (n + 1)
        pref_c = [0] * (n + 1)
        for i in range(n):
            pref_n[i + 1] = pref_n[i] + nums[i]
            pref_c[i + 1] = pref_c[i] + cost[i]

        total_c = pref_c[n]
        # Each line is (slope m = -pref_c[j], intercept b = dp[j])
        dq = deque([(0, 0)])
        dp = 0

        def is_redundant(l1, l2, l3):
            m1, b1 = l1
            m2, b2 = l2
            m3, b3 = l3
            return (b2 - b1) * (m2 - m3) >= (b3 - b2) * (m1 - m2)

        for r in range(1, n + 1):
            x = pref_n[r] + k
            while len(dq) >= 2 and dq[0][0] * x + dq[0][1] >= dq[1][0] * x + dq[1][1]:
                dq.popleft()
            m0, b0 = dq[0]
            dp = pref_n[r] * pref_c[r] + k * total_c + m0 * x + b0
            cand = (-pref_c[r], dp)
            while len(dq) >= 2 and is_redundant(dq[-2], dq[-1], cand):
                dq.pop()
            dq.append(cand)

        return dp