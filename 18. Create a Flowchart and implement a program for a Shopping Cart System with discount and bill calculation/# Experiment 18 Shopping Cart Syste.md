# Experiment 18: Shopping Cart System (Flowchart and Program)

## Aim
To create a flowchart and write a program for a Shopping Cart System with discount and bill calculation.

## Tools
Draw.io (flowchart), Python (program)

## Theory
- A **flowchart** shows the steps of a program as shapes and arrows.
- A **loop** repeats steps (here, once for every item in the cart).
- An **if-else** picks the discount based on the bill amount.
- **GST** (tax) is added **after** the discount.

| Shape         | Meaning          |
|---------------|------------------|
| Oval          | Start / Stop     |
| Slanted box   | Input / Output   |
| Rectangle     | Calculation      |
| Diamond       | Yes/No question  |

## Rules

| Subtotal            | Discount |
|---------------------|----------|
| ₹5000 or more       | 10%      |
| ₹2000 to ₹4999      | 5%       |
| Below ₹2000         | 0%       |

GST = 18% of (subtotal − discount)

## Pseudocode
```
BEGIN
  INPUT n
  subtotal = 0
  FOR i = 1 TO n
      INPUT price, qty
      subtotal = subtotal + price * qty
  END FOR
  IF subtotal >= 5000 THEN
      discount = 0.10 * subtotal
  ELSE IF subtotal >= 2000 THEN
      discount = 0.05 * subtotal
  ELSE
      discount = 0
  END IF
  gst = 0.18 * (subtotal - discount)
  total = subtotal - discount + gst
  DISPLAY total
END
```

## Program (Python)
```python
n = int(input("Number of items: "))
subtotal = 0
for i in range(n):
    price = float(input("Price: "))
    qty = int(input("Quantity: "))
    subtotal = subtotal + price * qty

if subtotal >= 5000:
    discount = 0.10 * subtotal
elif subtotal >= 2000:
    discount = 0.05 * subtotal
else:
    discount = 0

gst = 0.18 * (subtotal - discount)
total = subtotal - discount + gst
print("Subtotal:", subtotal)
print("Discount:", discount)
print("GST:", round(gst, 2))
print("Total:", round(total, 2))
```

## Procedure
1. Open **app.diagrams.net**, make a blank diagram and draw the flowchart using the 4 shapes.
2. Export it: **File → Export as → PNG**.
3. Open **VS Code**, create `cart.py` and type the program.
4. Open the terminal (**Ctrl + `**) and run: `python cart.py`.
5. Enter the items and note the bill.

## Output
```
Number of items: 2
Price: 1200
Quantity: 2
Price: 899
Quantity: 1
Subtotal: 3299.0
Discount: 164.95
GST: 564.13
Total: 3698.18
```

## Conclusion
Thus we created a flowchart and a Python program for a Shopping Cart System that applies the correct discount and 18% GST.

> **Easy to remember:** Add all items → give discount if bill is big → add 18% GST → show bill.
```

**One thing to watch:** this box has smaller code boxes inside it (the pseudocode, the program and the output). Some editors break when that happens. If the copied text looks messed up after the Pseudocode heading, tell me and I'll send it with those parts fixed.