class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack: list[int] = []
        max_area = 0
        n = len(heights)

        for i in range(n + 1):
            cur_height = 0 if i == n else heights[i]

            while stack and heights[stack[-1]] > cur_height:
                h = heights[stack.pop()]
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, h * width)

            stack.append(i)

        return max_area