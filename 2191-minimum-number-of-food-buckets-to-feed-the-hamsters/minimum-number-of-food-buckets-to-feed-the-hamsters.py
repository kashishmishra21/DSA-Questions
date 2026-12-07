class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        hamsters = list(hamsters)

        for i in range(n):
            if hamsters[i] == 'H':

                # Already fed by the left bucket
                if i > 0 and hamsters[i - 1] == 'B':
                    continue

                # Place bucket on the right
                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters[i + 1] = 'B'
                    buckets += 1

                # Place bucket on the left
                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters[i - 1] = 'B'
                    buckets += 1

                # Cannot feed this hamster
                else:
                    return -1

        return buckets