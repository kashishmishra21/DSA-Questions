class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a != root_b:
                parent[root_a] = root_b

        # Step 1: Connect indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group indices by their root
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(i)

        # Step 3: Sort characters within each group
        result = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            indices.sort()

            for i, char in zip(indices, chars):
                result[i] = char

        return "".join(result)