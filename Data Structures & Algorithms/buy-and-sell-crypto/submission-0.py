class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        bpi = 0 
        spi = 0
        maxprofit = 0
        
        for spi in range(len(prices)):
            if prices[spi] < prices[bpi]:
                bpi = spi 
            profit = prices[spi] - prices[bpi]
            if profit > maxprofit:
                maxprofit = profit

        return maxprofit 
        


        