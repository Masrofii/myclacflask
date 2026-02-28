def do_calc(op,int1,int2):
    if op == "add":
        return int1 + int2
    elif op == "sub":
        return int1 - int2
    elif op == "mul":
        return int1 * int2
    elif op == "div":
        return int1 / int2
    else:
        return "Invalid operator"