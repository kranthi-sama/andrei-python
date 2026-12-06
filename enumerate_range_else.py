# ==========================================
# 1. range()
# ==========================================
# range(start, stop, step) generates a sequence of numbers.
# It starts at 'start' (inclusive), and stops before 'stop' (exclusive).
print("--- range() Example ---")
for i in range(1, 10, 2):
    print(f"Number: {i}")

# ==========================================
# 2. enumerate()
# ==========================================
# enumerate(iterable) lets you loop over a sequence and get both
# the index and the item at the same time.
print("\n--- enumerate() Example ---")
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")

# ==========================================
# 3. else block in a while loop
# ==========================================
# The else block after a loop runs ONLY IF the loop finishes normally (without hits 'break').
# If the loop is terminated by a 'break' statement, the else block is skipped.

print("\n--- while-else Example (Completes normally) ---")
count = 0
while count < 3:
    print(f"Count is {count}")
    count += 1
else:
    print("Loop finished normally! (Else block executed)")

print("\n--- while-else Example (Terminated by break) ---")
count = 0
while count < 3:
    if count == 1:
        print("Breaking the loop early!")
        break
    print(f"Count is {count}")
    count += 1
else:
    print("This will NOT be printed because we hit 'break'.")
