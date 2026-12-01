class Solution:
    def isValid(self, s: str) -> bool:
        my_stack = []
        print(s)
        my_dict = {
            "]": "[",
            "}": "{",
            ")": "(",
        }
        for i in s:
            if i in my_dict:
                if my_stack == [] or my_stack.pop() != my_dict[i]:
                    return False
            else:
                my_stack.append(i)
        if my_stack == []:
            return True
        else:
            return False

