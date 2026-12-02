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

# 5. Main function to run the logbook application

def main():
    sightings = load_sightings()

    print("==============================")
    print("     BIRDWATCHING LOGBOOK")
    print("==============================")

    while True:
        print("\n1. Record a new bird sighting")
        print("2. Search for a specific bird")
        print("3. Search for a specific location")
        print("4. Display all recorded sightings")
        print("5. Exit")

        choice = input("\nChoose an option (1-5): ").strip()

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
            display_sightings(sightings)

        elif choice == "5":
            print("\nThank you for using the Birdwatching Logbook. Goodbye!")
            break

        else:
            print("\nInvalid option. Please choose again.")


if __name__ == "__main__":
    main()