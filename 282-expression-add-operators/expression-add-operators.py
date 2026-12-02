class Solution:
    def addOperators(self, num: str, target: int) -> list[str]:
        res: list[str] = []
        n = len(num)

        def dfs(index: int, path: list[str], cur_val: int, last_op: int) -> None:
            if index == n:
                if cur_val == target:
                    res.append("".join(path))
                return

            for end in range(index + 1, n + 1):
                token = num[index:end]
                if len(token) > 1 and token[0] == "0":
                    break

                val = int(token)

                if index == 0:
                    dfs(end, [token], val, val)
                else:
                    dfs(end, path + ["+", token], cur_val + val, val)
                    dfs(end, path + ["-", token], cur_val - val, -val)
                    new_prod = last_op * val
                    dfs(end, path + ["*", token], cur_val - last_op + new_prod, new_prod)

        dfs(0, [], 0, 0)
        return res