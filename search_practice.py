def search_by_bird(sightings, bird_name):
    results = []

    for sighting in sightings:
        if bird_name.lower() in sighting['bird'].lower():
            results.append(sighting)

    test_sightings = [
    {
        "bird": "Northern Cardinal",
        "location": "Gwarimpa",
        "date": "12-11-2026"
    },
    {
        "bird": "Blue Jay",
        "location": "Wuse",
        "date": "15-11-2026"
    },
    {
        "bird": "Kingfisher",
        "location": "Jabi Lake",
        "date": "20-11-2026"
    }
    ]

    results = search_by_bird(test_sightings, "king")

    for sighting in results:
        print(sighting)

    return results