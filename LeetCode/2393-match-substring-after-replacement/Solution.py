
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        from collections import defaultdict

        d = defaultdict(set)

        for old, new in mappings:
            d[old].add(new)

        for i in range(len(s) - len(sub) + 1):
            match = True

            for j in range(len(sub)):
                if sub[j] != s[i + j] and s[i + j] not in d[sub[j]]:
                    match = False
                    break

            if match:
                return True

        return False
