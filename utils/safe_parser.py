import math


ALLOWED_NAMES = {
    "x": 0,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "sqrt": math.sqrt,
    "log": math.log,
    "ln": math.log,
    "exp": math.exp,
    "pi": math.pi,
    "e": math.e,
    "abs": abs
}


BLOCKED_WORDS = [
    "import",
    "open",
    "exec",
    "eval",
    "os",
    "sys",
    "subprocess",
    "__",
    "input",
    "compile",
    "globals",
    "locals",
    "lambda"
]


def validate_expression(expression):
    if not expression or not expression.strip():
        raise ValueError("Please enter a function.")

    lowered = expression.lower()

    for word in BLOCKED_WORDS:
        if word in lowered:
            raise ValueError("Unsafe expression detected.")

    allowed_characters = set(
        "0123456789x+-*/().,^ abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    )

    for char in expression:
        if char not in allowed_characters:
            raise ValueError("Invalid character found in expression.")

    return expression.replace("^", "**")


def create_function(expression):
    cleaned_expression = validate_expression(expression)

    def f(x):
        safe_env = ALLOWED_NAMES.copy()
        safe_env["x"] = x
        return eval(cleaned_expression, {"__builtins__": {}}, safe_env)

    try:
        test_value = f(1)
        if not isinstance(test_value, (int, float)):
            raise ValueError
    except Exception as exc:
        raise ValueError("Invalid mathematical expression.") from exc

    return f