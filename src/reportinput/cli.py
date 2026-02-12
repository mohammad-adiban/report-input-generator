import sys
from .report_params import common_elements


def main() -> None:
    """
    CLI entry point.

    Usage:
        reportinput "input_a" "input_b"
    """
    if len(sys.argv) != 3:
        print('Usage: reportinput "input_a" "input_b"')
        raise SystemExit(1)

    input_a = sys.argv[1]
    input_b = sys.argv[2]
    print(common_elements(input_a, input_b))
