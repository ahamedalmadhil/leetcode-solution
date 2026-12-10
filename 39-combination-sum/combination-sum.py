class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result: list[list[int]] = []
        path: list[int] = []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                result.append(path.copy())
                return

            for i in range(start, len(candidates)):
                val = candidates[i]
                if val > remaining:
                    break

                path.append(val)
                # Pass `i` (not `i + 1`) so candidates[i] can be reused
                backtrack(i, remaining - val)
                path.pop()

        backtrack(0, target)
        return result