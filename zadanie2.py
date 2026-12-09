OPERATIONS = {"+", "-", "*", "/"}


def to_infix(expr):
    stack = []
    for word in expr.split():
        if word in OPERATIONS:
            right = stack.pop()
            left = stack.pop()
            stack.append("( " + left + " " + word + " " + right + " )")
        else:
            stack.append(word)
    return stack[0]


def to_postfix(expr):
    ops = []
    result = []
    for word in expr.split():
        if word == "(":
            continue
        elif word in OPERATIONS:
            ops.append(word)
        elif word == ")":
            result.append(ops.pop())
        else:
            result.append(word)
    return " ".join(result)


"""(z domaceho zadania)"""
def eval_expr(expr):
    stack = []
    for word in expr.split():
        if word in OPERATIONS:
            b = stack.pop()
            a = stack.pop()
            if word == "+":
                stack.append(a + b)
            elif word == "-":
                stack.append(a - b)
            elif word == "*":
                stack.append(a * b)
            else:
                stack.append(a / b)
        else:
            stack.append(float(word) if "." in word else int(word))
    return stack[0]

