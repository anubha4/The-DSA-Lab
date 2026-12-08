class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token in "+-*/":
                b = stack.pop()
                a = stack.pop()

                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                else:
                    result = abs(a) // abs(b)

                    if (a < 0) != (b < 0):
                        result = -result

                    stack.append(result)

            else:
                stack.append(int(token))

        return stack[-1]