class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        low = prices[0]                  # 지금까지 가장 싼 값
        best = 0                         # 지금까지 최대 이익
        for p in prices:
            low = min(low, p)            # 더 싸면 갱신
            best = max(best, p - low)    # 오늘 팔았을 때와 비교
        return best