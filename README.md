# Portfolio returns

[returns.py](./returns.py) calculates the arithmetic mean of daily returns, the compounded return, and the ending value of a &#36;100 investment. It assumes no fees, deposits, or withdrawals.

## Usage

Requires Python 3.8 or later. The script uses only the standard library. Pass each daily percentage change as a separate number, in chronological order.

```sh
python returns.py 20 -20
```

```text
Average daily return    0.00%
Total return           -4.00%
Ending balance         $96.00
```

![Portfolio balance over two days, from &#36;100 to &#36;120 to &#36;96](./balance.svg)

## Calculation

The script converts each percentage to a decimal rate and compounds the changes. For the example above, `1.20 × 0.80 − 1 = −0.04`.

## Tests

```sh
python -m doctest -v returns.py
```

The five tests cover consecutive gains, a gain followed by a loss, a recovery to the starting balance, an empty series, and a total loss.
