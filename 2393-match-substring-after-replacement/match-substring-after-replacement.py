class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mapping = {}

        for old, new in mappings:
            if old not in mapping:
                mapping[old] = set()
            mapping[old].add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            matched = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if sub[j] in mapping and s[i + j] in mapping[sub[j]]:
                    continue

                matched = False
                break

            if matched:
                return True

        return False