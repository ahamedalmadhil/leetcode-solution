class Solution:
    def minimumPairRemoval(self, nums: list[int]) -> int:
        arr = list(nums)
        operations = 0

        def is_non_decreasing(seq: list[int]) -> bool:
            return all(seq[i] >= seq[i - 1] for i in range(1, len(seq)))

        while not is_non_decreasing(arr):
            min_sum = arr[0] + arr[1]
            best_idx = 0

            for i in range(1, len(arr) - 1):
                pair_sum = arr[i] + arr[i + 1]
                if pair_sum < min_sum:
                    min_sum = pair_sum
                    best_idx = i

            arr[best_idx : best_idx + 2] = [min_sum]
            operations += 1

        return operations