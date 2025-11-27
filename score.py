import sys
if len(sys.argv) > 1:
    scores = sys.argv[1:]
    print("User provided input values:")
else:
    print("No command-line input provided. Using default values:")
    scores = ["10", "20", "30", "40"]

scores = list(map(int, scores))

total = sum(scores)
average = total / len(scores)
maximum = max(scores)
minimum = min(scores)

print("Sum of scores =", total)
print("Average of scores =", average)
print("Maximum score =", maximum)
print("Minimum score =", minimum)
