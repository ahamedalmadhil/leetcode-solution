from collections import Counter


class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        freq = Counter(answers)
        total = 0

        for ans, count in freq.items():
            group_size = ans + 1
            groups = (count + group_size - 1) // group_size
            total += groups * group_size

        return total