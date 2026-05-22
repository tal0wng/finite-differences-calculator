def format_number(value):
    if abs(value - round(value)) < 1e-10:
        return str(int(round(value)))

    formatted = f"{value:.6f}"
    formatted = formatted.rstrip("0").rstrip(".")
    return formatted


def forward_difference(f, x, h):
    return (f(x + h) - f(x)) / h


def backward_difference(f, x, h):
    return (f(x) - f(x - h)) / h


def central_difference(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


def solve_finite_difference(f, expression, x, h, method):
    fx = f(x)
    fx_plus_h = f(x + h)
    fx_minus_h = f(x - h)

    x_text = format_number(x)
    h_text = format_number(h)
    x_plus_h_text = format_number(x + h)
    x_minus_h_text = format_number(x - h)

    fx_text = format_number(fx)
    fx_plus_h_text = format_number(fx_plus_h)
    fx_minus_h_text = format_number(fx_minus_h)

    if method == "forward":
        result = forward_difference(f, x, h)
        result_text = format_number(result)
        formula = r"f'(x) \approx \frac{f(x+h)-f(x)}{h}"

        substitution = (
            f"f'({x_text}) ≈ [f({x_text} + {h_text}) - f({x_text})] / {h_text}"
        )

        computation = (
            f"f'({x_text}) ≈ [{fx_plus_h_text} - {fx_text}] / {h_text}"
        )

        simplified = (
            f"f'({x_text}) ≈ {result_text}"
        )

    elif method == "backward":
        result = backward_difference(f, x, h)
        result_text = format_number(result)
        formula = r"f'(x) \approx \frac{f(x)-f(x-h)}{h}"

        substitution = (
            f"f'({x_text}) ≈ [f({x_text}) - f({x_text} - {h_text})] / {h_text}"
        )

        computation = (
            f"f'({x_text}) ≈ [{fx_text} - {fx_minus_h_text}] / {h_text}"
        )

        simplified = (
            f"f'({x_text}) ≈ {result_text}"
        )

    elif method == "central":
        result = central_difference(f, x, h)
        result_text = format_number(result)
        formula = r"f'(x) \approx \frac{f(x+h)-f(x-h)}{2h}"

        substitution = (
            f"f'({x_text}) ≈ [f({x_text} + {h_text}) - f({x_text} - {h_text})] / 2({h_text})"
        )

        computation = (
            f"f'({x_text}) ≈ [{fx_plus_h_text} - {fx_minus_h_text}] / {format_number(2 * h)}"
        )

        simplified = (
            f"f'({x_text}) ≈ {result_text}"
        )

    else:
        raise ValueError("Invalid method selected.")

    return {
        "expression": expression,
        "method": method.title(),
        "x": x,
        "h": h,
        "x_text": x_text,
        "h_text": h_text,
        "x_plus_h_text": x_plus_h_text,
        "x_minus_h_text": x_minus_h_text,
        "fx": fx,
        "fx_plus_h": fx_plus_h,
        "fx_minus_h": fx_minus_h,
        "fx_text": fx_text,
        "fx_plus_h_text": fx_plus_h_text,
        "fx_minus_h_text": fx_minus_h_text,
        "formula": formula,
        "substitution": substitution,
        "computation": computation,
        "simplified": simplified,
        "result": result,
        "result_text": result_text
    }