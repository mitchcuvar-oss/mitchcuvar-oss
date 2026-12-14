# Python calculator with input recovery

A command-line calculator for addition, subtraction, multiplication and division. If the second number is invalid, the calculator keeps the first number and asks again for the second. A zero divisor or an oversized result returns the user to the menu.

**Stack:** Python 3.9+, standard library only. Run these commands from this directory.

```sh
python3 calculator.py
python3 -m unittest -v
```

```mermaid
flowchart TD
    A[Menu] -->|Choose operation| B[Read first number]
    B --> C[Read second number]
    C -->|Invalid entry| C
    C -->|Valid pair| D[Compute]
    D -->|Result or error| A
    A -->|Quit| E[Exit]
```

Try option 4, enter 9, then type `abc` and finally `2`. The result is 4.5. Enter 5 to quit. The parser accepts signed integers and decimals. It rejects scientific notation, NaN and infinity. Decimal calculations use binary floats, so results can reflect rounding.
