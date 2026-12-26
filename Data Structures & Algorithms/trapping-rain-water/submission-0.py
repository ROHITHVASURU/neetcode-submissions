class Solution:
    def trap(self, height: List[int]) -> int:
        peak = height.index(max(height))
        volume = 0

        current_peak = 0
        for i in range(peak):
            if height[i] < current_peak:
                volume += current_peak - height[i]
            else:
                current_peak = height[i]
        
        current_peak = 0
        for j in range(len(height)-1, peak, -1):
            if height[j] < current_peak:
                volume += current_peak - height[j]
            else:
                current_peak = height[j]
        return volume