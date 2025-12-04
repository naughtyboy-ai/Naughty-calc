import math

def evaluate_expression(expr):
    try:
        # Replace ^ with ** for power
        expr = expr.replace('^', '**')
        # Safe eval
        result = eval(expr, {"__builtins__": None}, {
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log10,
            "pi": math.pi,
            "e": math.e,
            "pow": math.pow
        })
        return result
    except Exception as e:
        return f"Error: {str(e)}"

while True:
    expr = input("Enter math expression (or type 'exit'): ")
    if expr.lower() == 'exit':
        break
    print("Result:", evaluate_expression(expr))