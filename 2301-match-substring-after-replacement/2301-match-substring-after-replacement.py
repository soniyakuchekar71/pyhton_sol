
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        # Step 1: Create a mapping dictionary
        mp = {}

        for old, new in mappings:
            if old not in mp:
                mp[old] = set()
            mp[old].add(new)

        # Step 2: Check every possible substring
        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):

            # Step 3: Compare characters
            j = 0

            while j < m:
                a = sub[j]
                b = s[i + j]

                # Characters must match or be replaceable
                if a != b and b not in mp.get(a, set()):
                    break

                j += 1

            # All characters matched
            if j == m:
                return True

        return False
