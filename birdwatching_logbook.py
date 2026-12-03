import matplotlib.pyplot as plt
from datetime import datetime
import json

# 1. Load existing sightings from JSON file
def load_sightings():
    try:
        with open("sightings.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


# 2. Save all sightings
def save_sightings(sightings):
    with open("sightings.json", "w", encoding="utf-8") as file:
        json.dump(sightings, file, indent=4)

# 3. Record a new bird sighting
def record_bird():
    bird = input("\nBirdname: ").strip()
    location = input("Observation location: ").strip()
    date = input("Observation date (DD-MM-YYYY): ").strip()
    weather = input("Weather: ").strip()
    time = input("Observation time: ").strip()

    if bird and location and date:
        sighting = {
            "bird": bird,
            "location": location,
            "date": date,
            "weather": weather,
            "time": time
        }

        return sighting

    
    print("\nError: Bird name, location, and date are required.")
    return None

# 4. Display all recorded sightings
def display_sightings(sightings):
    if not sightings:
        print("\nNo observations have been recorded yet.")
        return

    print("\n========== YOUR OBSERVATIONS ==========")

    for sighting in sightings:
        print("------------------------------")
        print(f"Bird: {sighting['bird']}")
        print(f"Location: {sighting['location']}")
        print(f"Date: {sighting['date']}")
        print(f"Weather: {sighting.get('weather', 'Unknown')}")
        print(f"Time: {sighting.get('time', 'Unknown')}")

    print("------------------------------")
    print(f"Total observations recorded: {len(sightings)}")

# 5. Search for a specific bird in the sightings
def search_by_bird(sightings, bird_name):
    results = []

    for sighting in sightings:
        if bird_name.lower() in sighting["bird"].lower():
            results.append(sighting)

    return results

def search_by_date_range(sightings, start_date, end_date):
    results = []

    start = datetime.strptime(start_date, "%d-%m-%Y")
    end = datetime.strptime(end_date, "%d-%m-%Y")

    for sighting in sightings:
        sighting_date = datetime.strptime(sighting["date"], "%d-%m-%Y")

        if start <= sighting_date <= end:
            results.append(sighting)

    return results

def find_date_range(sightings):
    start_date = input("\nEnter the start date (DD-MM-YYYY): ").strip()
    end_date = input("Enter the end date (DD-MM-YYYY): ").strip()

    if not start_date or not end_date:
        print("\nError: Both start and end dates are required for searching.")
        return

    try:
        results = search_by_date_range(sightings, start_date, end_date)

        if datetime.strptime(start_date, "%d-%m-%Y") > datetime.strptime(end_date, "%d-%m-%Y"):
            print("\nError: Start date cannot be later than end date.")
            return
    except ValueError:
        print("\nError: Invalid date format. Please use DD-MM-YYYY.")
        return

    except ValueError:
        print("\nError: Invalid date format. Please use DD-MM-YYYY.")
        return

    if results:
        print("\n========== SEARCH RESULTS ==========")
        display_sightings(results)
    else:
        print(f"\nNo matching sightings found between {start_date} and {end_date}.")


def search_by_location(sightings, location_name):
    results = []

    for sighting in sightings:
        if location_name.lower() in sighting["location"].lower():
            results.append(sighting)

    return results

def find_location(sightings):
    location_name = input("\nEnter the location name to search for: ").strip()

    if not location_name:
        print("\nError: Location name is required for searching.")
        return

    results = search_by_location(sightings, location_name)

    if results:
        print("\n========== SEARCH RESULTS ==========")
        display_sightings(results)
    else:
        print(f"\nNo matching sightings found.")


def search_by_date(sightings, date):
    results = []

    for sighting in sightings:
        if date == sighting["date"].strip():
            results.append(sighting)

    return results

def find_bird(sightings):
    bird_name = input("\nEnter the bird name to search for: ").strip()

    if not bird_name:
        print("\nError: Bird name is required for searching.")
        return

    results = search_by_bird(sightings, bird_name)

    if results:
        print("\n========== SEARCH RESULTS ==========")
        display_sightings(results)
    else:
        print(f"\nNo matching sightings found.")

def count_sightings_by_bird(sightings):
    bird_counts = {}

    for sighting in sightings:
        bird_name = sighting["bird"].strip().lower()

        bird_counts[bird_name] = bird_counts.get(bird_name, 0) + 1

    return bird_counts

def count_sightings_by_location(sightings):
    location_counts = {}

    for sighting in sightings:
        location = sighting["location"].strip().lower()

        location_counts[location] = location_counts.get(location, 0) + 1

    return location_counts

def display_statistics(sightings):
    if not sightings:
        print("\nNo observations have been recorded yet.")
        return
    
    bird_counts = count_sightings_by_bird(sightings)
    location_counts = count_sightings_by_location(sightings)

    total_sightings = len(sightings)
    total_species = len(bird_counts)

    highest_bird_count = max(bird_counts.values())
    highest_location_count = max(location_counts.values())

    most_observed_birds = []
    most_visited_locations = []

    for bird, count in bird_counts.items():
        if count == highest_bird_count:
            most_observed_birds.append(bird.title())

    for location, count in location_counts.items():
        if count == highest_location_count:
            most_visited_locations.append(location.title())

    print("\n========== BIRDWATCHING STATISTICS ==========")

    print(f"\nTotal sightings recorded: {total_sightings}")
    print(f"Total unique bird species observed: {total_species}")

    print("\nMost observed bird species:")
    print(", ".join(most_observed_birds))
    print(f"Number of observations for the most observed species: {highest_bird_count}")

    print("\nMost visited observation locations:")
    print(", ".join(most_visited_locations))
    print(f"Number of observations for the most visited locations: {highest_location_count}")


    print("\nSightings by bird:")

    for bird, count in bird_counts.items():
        print(f"{bird.title()}: {count}")

    print("\nSightings by location:")

    for location, count in location_counts.items():
        print(f"{location.title()}: {count}")

    print("\n=============================================")

def display_charts(sightings):
    if not sightings:
        print("\nNo observations have been recorded yet.")
        return

    bird_counts = count_sightings_by_bird(sightings)
    location_counts = count_sightings_by_location(sightings)

    # Prepare bird chart data
    birds = [bird.title() for bird in bird_counts.keys()]
    bird_totals = list(bird_counts.values())

    # Bar chart for sightings by bird
    plt.figure(figsize=(10, 5))

    plt.bar(birds, bird_totals, color="skyblue")

    plt.xlabel("Bird Species")
    plt.ylabel("Number of Sightings")
    plt.title("Sightings by Bird Species")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.savefig("bird_sightings.png", dpi=300, bbox_inches="tight")

    # Prepare location chart data
    locations = [location.title() for location in location_counts.keys()]
    location_totals = list(location_counts.values())

    # Bar chart for sightings by location
    plt.figure(figsize=(10, 5))

    plt.bar(locations, location_totals, color="lightgreen")

    plt.xlabel("Observation Locations")
    plt.ylabel("Number of Sightings")
    plt.title("Sightings by Location")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.savefig("location_sightings.png", dpi=300, bbox_inches="tight")
    plt.show()

# 6. Main function to run the logbook application

def main():
    sightings = load_sightings()

    print("==============================")
    print("     BIRDWATCHING LOGBOOK")
    print("==============================")

    while True:
        print("\n1. Record a new bird sighting")
        print("2. Search by bird name")
        print("3. Search by location")
        print("4. Search by date range")
        print("5. Display all recorded sightings")
        print("\n6. Display statistics")
        print("7. View charts")
        print("8. Exit")

        choice = input("\nChoose an option (1-8): ").strip()

        if choice == "1":
            sighting = record_bird()

            if sighting is not None:
                sightings.append(sighting)
                save_sightings(sightings)
                print("\nObservation recorded and saved successfully!")

        elif choice == "2":
            find_bird(sightings)


        elif choice == "3":
            find_location(sightings)

        elif choice == "4":
            find_date_range(sightings)

        elif choice == "5":
            display_sightings(sightings)

        elif choice == "6":
            display_statistics(sightings)

        elif choice == "7":
            display_charts(sightings)

        elif choice == "8":
            print("\nThank you for using the Birdwatching Logbook. Goodbye!")
            break

        else:
            print("\nInvalid option. Please choose again.")


if __name__ == "__main__":
    main()