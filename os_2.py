# Uloha 1 to infix
def to_infix(expression):
    stack = []

    for word in expression.split():
        if word in ["+", "-", "*", "/"]:
            b = stack.pop()
            a = stack.pop()
            stack.append("( " + a + " " + word + " " + b + " )")
        else:
            stack.append(word)

    return stack.pop()

#Uloha 2 to postfix#
def to_postfix(expression):
    stack = []
    result = []

    for word in expression.split():
        if word == "(":
            continue
        elif word in ["+", "-", "*", "/"]:
            stack.append(word)
        elif word == ")":
            result.append(stack.pop())
        else:
            result.append(word)

    return " ".join(result)

def eval_expr(expression):
    stack = []

    for word in expression.split():
        if word in ["+", "-", "*", "/"]:
            b = stack.pop()
            a = stack.pop()

            if word == "+":
                stack.append(a + b)
            elif word == "-":
                stack.append(a - b)
            elif word == "*":
                stack.append(a * b)
            elif word == "/":
                stack.append(a / b)
        else:
            stack.append(float(word))

    return stack.pop()


print(to_infix("1 2 + 3 *"))
print(to_postfix("( 3 * ( 1 + 2 ) )"))
print(eval_expr("3 1 2 + *"))