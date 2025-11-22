import sys

RATE_PER_UNIT = 5  

if len(sys.argv) != 2:
    print("Usage: python electricity_bill.py <units>")
    sys.exit(1)

try:
    units = int(sys.argv[1])
except ValueError:
    print("Error: Units must be an integer.")
    sys.exit(1)

bill = units * RATE_PER_UNIT
print(f"Electricity Bill for {units} units: ₹{bill}")
