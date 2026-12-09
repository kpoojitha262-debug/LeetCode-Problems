class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        can_map = {}
        for old_c, new_c in mappings:
            if old_c not in can_map:
                can_map[old_c] = set()
            can_map[old_c].add(new_c)

        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            valid = True
            for j in range(m):
                sc = s[i + j]
                bc = sub[j]
                if sc == bc:
                    continue
                if bc not in can_map or sc not in can_map[bc]:
                    valid = False
                    break
            if valid:
                return True
        return False