# The return gap

A finance notebook for checking AI-generated code against math you can do by hand.

## Why does a 20% gain followed by a 20% loss leave you down 4%?

Suppose you invest &#36;100 and leave it alone for two days. There are no fees, deposits, or withdrawals.

![Two-day portfolio balance rising from &#36;100 to &#36;120 and then dropping to &#36;96](./balance.svg)

| Period | Starting balance | Return | Change | Ending balance |
|:---|---:|---:|---:|---:|
| Day 1 | &#36;100 | +20% | +&#36;20 | &#36;120 |
| Day 2 | &#36;120 | −20% | −&#36;24 | **&#36;96** |

The **average daily return** is 0%. The **total return** is −4%. On day two, the same percentage applies to a higher balance. That costs you an extra &#36;4.

### The bug

A function that reports `sum(returns)` as the total return gives 0% here. A one-day test would pass because adding and compounding give the same result for a single day. A gain followed by an equal percentage loss exposes the mistake.

### The fix

Multiply the growth factors for each period, then subtract one. For a gain of `r` followed by an equal percentage loss, the result is always **−r²**.

```text
(1 + r) × (1 − r) − 1 = −r²
```

Double the size of the swing and the loss quadruples. A 10% rise and fall costs 1%. A 20% rise and fall costs 4%.

### Run the example

[Open the Python source](./returns.py) or run this command from the project folder with Python 3.8 or later. Enter 20 for a 20% gain and -20 for a 20% loss.

```sh
python returns.py 20 -20
```

```text
Average daily return    0.00%
Total return           -4.00%
Ending balance         $96.00
```

Run `python -m doctest -v returns.py` to check five cases, including a full loss and an empty series.

### Try changing the numbers

After a 20% loss, what gain would bring you back to even?

<details>
<summary>Show the calculation</summary>

A &#36;100 starting balance falls to &#36;80. You need to earn &#36;20 on that &#36;80, so the required gain is **25%**. Try `python returns.py -20 25` to verify it.

</details>
