"""Minimal native SpaghUI community pack for testing the Manager."""
from utility_fields import number, utility


def double_value(value):
    return f"Manager test OK | {value:g} x 2 = {value * 2:g}"


NODE = utility(
    "Manager Test", "Manager Test", double_value,
    (number("value", "Value", default=21, minimum=-1000000, maximum=1000000),),
    (("out", "Result", "text"),),
    icon="T", description="Doubles a number and returns a test message as text.",
)
