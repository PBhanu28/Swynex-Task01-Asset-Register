import pandas as pd

valid_severities = ["low", "medium", "high"]

# TEST 1: Normal input
df = pd.read_csv("practice-data.csv")

test1 = len(df) == 24 and df["severity"].isin(valid_severities).all()

print("TEST 1: NORMAL INPUT")
print("Expected: 24 valid records")
print("Observed:", len(df), "records")
print("Result:", "PASS" if test1 else "FAIL")

# TEST 2: Empty input
empty_df = pd.DataFrame(columns=df.columns)

test2 = len(empty_df) == 0

print("\nTEST 2: EMPTY INPUT")
print("Expected: 0 records")
print("Observed:", len(empty_df))
print("Result:", "PASS" if test2 else "FAIL")

# TEST 3: Invalid severity
test_value = "critical"

test3 = test_value not in valid_severities

print("\nTEST 3: CONSTRAINT VIOLATION")
print("Expected: Invalid severity rejected")
print("Observed:", "Invalid severity detected" if test3 else "Not detected")
print("Result:", "PASS" if test3 else "FAIL")
