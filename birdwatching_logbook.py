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

# 5. Main function to run the logbook application
def main():
    sightings = load_sightings()
 

    print("==============================")
    print("     BIRDWATCHING LOGBOOK")
    print("==============================")

    while True:
        sighting = record_bird()

        if sighting is not None:
            sightings.append(sighting)
            save_sightings(sightings)

            print("\nObservation recorded and saved successfully!")

            while True:
                answer = input("\nDo you want to record another observation? (yes/no): ").strip().lower()

                if answer in ["yes", "no"]:
                    break

                print("Invalid response. Please enter 'yes' or 'no'.")

            if answer == "no":
                break

        display_sightings(sightings)

        print("\nThank you for using the Birdwatching Logbook. Goodbye!")

if __name__ == "__main__":
    main()
