"""Compare the mean and compounded returns on $100, without cash flows."""
import argparse
from math import isclose, isfinite, prod


def total_return(returns):
    """Compound decimal returns over consecutive periods.

    >>> isclose(total_return([0.20, -0.20]), -0.04)
    True
    >>> isclose(total_return([0.20, 0.20]), 0.44)
    True
    >>> isclose(total_return([-0.20, 0.25]), 0, abs_tol=1e-12)
    True
    >>> total_return([])
    0
    >>> total_return([-1.00, 0.50])
    -1.0
    """
    return prod(1 + rate for rate in returns) - 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("changes", type=float, nargs="*", default=[20, -20],
                        help="Daily returns in percent, e.g. 20 -20")
    changes = parser.parse_args().changes
    if any(not isfinite(change) or change < -100 for change in changes):
        parser.error("Each return must be finite and at least -100 percent.")

    rates = [change / 100 for change in changes]
    net = total_return(rates)
    if not isfinite(100 * (1 + net)):
        parser.error("The resulting balance is too large to display.")
    average = sum(rates) / len(rates)
    print(f"Average daily return   {average: .2%}")
    print(f"Total return           {net: .2%}")
    print(f"Ending balance         ${100 * (1 + net):,.2f}")


if __name__ == "__main__":
    main()
