from pkg.calculator import Calculator

calc = Calculator()
print("Test 1: '3 + 5'")
try:
    print(calc.evaluate("3 + 5"))
except Exception as e:
    print(f"ERROR: {e}")

print("Test 2: '10 / 2'")
try:
    print(calc.evaluate("10 / 2"))
except Exception as e:
    print(f"ERROR: {e}")

print("Test 3: '2 * 3 + 4'")
try:
    print(calc.evaluate("2 * 3 + 4"))
except Exception as e:
    print(f"ERROR: {e}")
