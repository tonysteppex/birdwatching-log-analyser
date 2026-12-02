def display_sightings(sightings):
    for sighting in sightings:
        print(f"Bird: {sighting['bird']}")
        print(f"Location: {sighting['location']}")
        print(f"Date: {sighting['date']}")
        print(f"Weather: {sighting.get('weather', 'unknown')}")
        print(f"Time: {sighting.get('time', 'unknown')}")
        print("-" * 30)


sightings = [
    {
        "bird": "Northern Cardinal",
        "location": "Gwarimpa",
        "date": "12-11-2026",
        "weather": "Sunny",
        "time": "08:00 AM"
    },
    {
        "bird": "Blue Jay",
        "location": "Wuse",
        "date": "15-11-2026",
    }
]

display_sightings(sightings)