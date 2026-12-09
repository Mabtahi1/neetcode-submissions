class Solution:
    def isValid(self, s: str) -> bool:
        mapval = {")":"(", "]":"[", "}":"{"}
        stack = []

        for char in s:
            if char in mapval:
                if stack and stack[-1] == mapval[char]:
                    stack.pop()
                else:
                    return False    

            else:
                stack.append(char)

        return True if not stack else False                