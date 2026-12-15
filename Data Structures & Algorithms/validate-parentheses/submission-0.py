class Solution:
    def isValid(self, s: str) -> bool:
        open_brackets = set(["(", "[", "{"])
        ### close_brackets = set([")", "]", "}"])

        ### brackets = {"(": 0, "[": 0, "{":0}
        brak = {")": "(", "]": "[", "}":"{"}
        stack = []

        for el in s:
            if el in open_brackets:
                stack.append(el)
                # brackets[el] += 1
            else:
                if not stack:
                    return False
                open_side = stack.pop()
                if open_side != brak[el]:
                    return False
        
        return len(stack)==0
