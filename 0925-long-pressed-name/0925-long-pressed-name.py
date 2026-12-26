class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        if set(typed) != set(name):
            return False

        l1 = set(name)
        for i in l1:
            if typed.count(i) >= name.count(i):
                continue
            else:
                return False

        # 3. Verify order AND ensure extra characters repeat the previous character
        i = 0
        for j in range(len(typed)):
            if i < len(name) and name[i] == typed[j]:
                i += 1
            elif j > 0 and typed[j] == typed[j - 1]:
                continue
            else:
                return False
                
        return i == len(name)
