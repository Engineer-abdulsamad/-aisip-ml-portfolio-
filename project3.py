# A program designated to processes a list of African city populations and finds the top 3 largest.
cities = []

# Step 1: Input loop
while True:
    city = input("Enter city name (or 'done' to finish): ")
    if city.lower() == "done":
        break

    try:
        population = int(input("Enter population: "))
    except ValueError:
        print("Please enter a valid number")
        continue


    cities.append((city, population))

# Step 2: Check if enough data
if len(cities) < 3:
    print("Please enter at least 3 cities")
    exit()

# Step 3: Sort
cities.sort(key=lambda x: x[1], reverse=True)

# Step 4: Get top 3
top3 = cities[:3]

for city, pop in top3:
    print(city, '-', pop)

