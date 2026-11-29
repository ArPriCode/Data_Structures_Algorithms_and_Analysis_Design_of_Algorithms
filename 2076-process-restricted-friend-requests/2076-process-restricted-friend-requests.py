class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        res = []
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            if root_u == root_v:
                res.append(True)
                continue

            can_connect = True
            for x, y in restrictions:
                root_x, root_y = find(x), find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    can_connect = False
                    break

            if can_connect:
                parent[root_u] = root_v
                res.append(True)
            else:
                res.append(False)

        return res