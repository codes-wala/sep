# Experiment 13: Special Value Testing of a Calculator

**Aim:** Write and run unit tests for a calculator using zero, negative numbers and large values.

**Verified:** The exact Python code below was executed with Python 3.12.10; all 14 tests passed.

## Related theory

Unit testing checks a small part of a program, such as a function, independently. In a calculator, addition, subtraction, multiplication and division can each be tested by supplying inputs and comparing the actual result with an expected answer. Python's built-in `unittest` module automates these checks. A test passes when the observed behavior matches the expected behavior and fails when they differ, helping identify mistakes quickly.

Special Value Testing selects inputs that are likely to reveal errors because of their special behavior. For a calculator, zero checks cases such as multiplication by zero, negative numbers check sign handling, and large values check calculations involving large magnitudes. Invalid inputs also need testing: division by zero should raise the intended error instead of returning an answer. Checking both valid results and expected errors helps assess whether the calculator handles these selected cases correctly.

## 1. Get ready

1. Open **VS Code**. Create a folder named **SEP_Exp13** on your Desktop using File Explorer.
2. In VS Code, select **File → Open Folder**, choose **SEP_Exp13**, and click **Select Folder**. If asked, trust this folder you just created.
3. Select **Terminal → New Terminal**. The terminal is the panel where you type commands and press **Enter**.
4. Type `python --version` and press Enter. You should see `Python 3.x.x`. If it fails, try `py --version`; if that works, use `py` instead of `python` in Step 4 below.

If neither works, install Python 3 from the [official Python Windows downloads page](https://www.python.org/downloads/windows/), following its installation prompts. Enable **Add Python to PATH** if offered. Close and reopen VS Code, reopen your folder, and repeat the version check. If VS Code is missing, install it from [its official download page](https://code.visualstudio.com/download).

**No extra Python packages are needed.** The tests use Python's built-in `unittest` module.

## 2. Create the program

Select **File → New Text File**, then **Ctrl+S**. Save it inside **SEP_Exp13** with the exact name **exp13.py**. Copy the entire code below into it and press **Ctrl+S** again. Copy only the code inside the box, preserving the spaces at the start of lines.

```python
import unittest


# Calculator operations
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# Each method starting with test_ is one unit test.
class TestCalculator(unittest.TestCase):
    def test_add_zero(self):
        self.assertEqual(add(0, 5), 5)

    def test_subtract_zero(self):
        self.assertEqual(subtract(0, 5), -5)

    def test_multiply_zero(self):
        self.assertEqual(multiply(9, 0), 0)

    def test_divide_zero_numerator(self):
        self.assertEqual(divide(0, 5), 0.0)

    def test_add_negative(self):
        self.assertEqual(add(-5, -3), -8)

    def test_subtract_negative(self):
        self.assertEqual(subtract(-5, -3), -2)

    def test_multiply_negative(self):
        self.assertEqual(multiply(-5, -3), 15)

    def test_divide_negative(self):
        self.assertEqual(divide(-10, 2), -5.0)

    def test_add_large(self):
        self.assertEqual(add(10**12, 10**12), 2_000_000_000_000)

    def test_subtract_large(self):
        self.assertEqual(subtract(10**12, 1), 999_999_999_999)

    def test_multiply_large(self):
        self.assertEqual(multiply(10**12, 10**12), 10**24)

    def test_divide_large(self):
        self.assertEqual(divide(10**12, 2), 500_000_000_000.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(5, 0)

    def test_zero_divided_by_zero(self):
        with self.assertRaises(ValueError):
            divide(0, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
```

## 3. Understand what is being tested

| Input category | Test calculations → expected results |
| --- | --- |
| Zero | `0 + 5 → 5`; `0 - 5 → -5`; `9 × 0 → 0`; `0 ÷ 5 → 0.0` |
| Negative | `-5 + (-3) → -8`; `-5 - (-3) → -2`; `-5 × (-3) → 15`; `-10 ÷ 2 → -5.0` |
| Large | `10¹² + 10¹² → 2 × 10¹²`; `10¹² - 1 → 999999999999`; `10¹² × 10¹² → 10²⁴`; `10¹² ÷ 2 → 500000000000.0` |
| Invalid division | `5 ÷ 0` and `0 ÷ 0` → each must raise `ValueError` |

`10**12` means 10 raised to power 12. Underscores in numbers only improve readability: `1_000` equals `1000`.

`assertEqual(actual, expected)` checks that the answer is correct. `assertRaises(ValueError)` checks that invalid division produces the intended error; catching this expected error makes the test **pass**. `verbosity=2` prints each test's name. These features are documented in [Python's unittest reference](https://docs.python.org/3/library/unittest.html).

## 4. Run and verify

1. Press **Ctrl+S** to save. Click inside the terminal opened earlier.
2. Type the command below and press **Enter**:

   ```text
   python exp13.py
   ```

   If `py` worked in Step 1, use `py exp13.py` instead. The program runs automatically; you do not need to enter any numbers.

3. Look for **14 test lines ending in `ok`**, followed by a summary like this (the time may differ):

   ```text
   ----------------------------------------------------------------------
   Ran 14 tests in 0.001s

   OK
   ```

4. Take a screenshot of the terminal output for your practical record if required.

**If something goes wrong:**

- **“Can't open file”**: open **SEP_Exp13** using File → Open Folder, open a new terminal, and ensure the saved filename is `exp13.py`, not `exp13.py.txt`.
- **`IndentationError` or `SyntaxError`**: replace the file contents with the complete code above, keeping its indentation, then save and rerun.
- **`FAILED` or `ERROR`**: read the named failing test, check its code against the original above, save and rerun. Only `OK` confirms that all tests passed.

## 5. Result and short viva answer

**Result to write after getting `OK`:** “Implemented a calculator and successfully executed 14 unit tests using Special Value Testing. The tested zero, negative and large inputs produced the expected results, and division by zero raised the expected error.”

**Why these values?** Zero tests special arithmetic behavior, negative numbers test sign handling, and large values test calculations at a larger scale. Passing these tests confirms these specific cases; it does not prove correctness for every possible input.
