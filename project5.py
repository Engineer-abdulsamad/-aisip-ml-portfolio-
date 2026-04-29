#  A program using a function that takes a list of student scores and returns the average, highest, and lowest using tuple unpacking.

scores = []
while True:
    entry = input("Enter score (or 'done'): ")
    if entry == "done":
        break
    try:
        scores.append(float(entry))
    except ValueError:
        print("Invalid input")

def analyze_scores(scores):
    average = sum(scores) / len(scores)
    highest = max(scores)
    lowest = min(scores)

    return average, highest, lowest

if scores:
    avg, high, low = analyze_scores(scores)
    print("Average:", avg)
    print("Highest:", high)
    print("Lowest:", low)
else:
    print("No scores entered")