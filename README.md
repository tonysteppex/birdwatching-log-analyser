# Birdwatching Logbook

A Python command-line application for recording, managing, searching and analysing birdwatching observations.

The project was developed as part of my journey into Python programming, with a practical interest in birdwatching and a long-term goal of exploring artificial intelligence and computer vision.

## Features

### Observation Management
- Record bird names, observation locations, dates, weather conditions and observation times.
- Save observations in a JSON file.
- Load previously recorded observations when the application starts.
- Preserve existing observations between sessions.

### Search and Filtering
- Search observations by bird name.
- Search observations by location.
- Filter observations within a date range.
- Display all recorded observations.

### Statistics
- Calculate the total number of sightings.
- Count the number of different bird species recorded.
- Calculate sightings per bird.
- Calculate sightings per observation location.
- Identify the most frequently observed birds and locations, including ties.

### Data Visualisation
- Generate a bar chart showing sightings by bird species.
- Generate a bar chart showing sightings by observation location.
- Save charts as high-resolution PNG images.

## Technologies Used

- Python
- JSON for data storage
- Matplotlib for data visualisation
- Git and GitHub for version control

## Project Structure

```text
bird/
│
├── birdwatching_logbook.py
├── sightings.json
├── requirements.txt
├── README.md
├── bird_sightings.png
├── location_sightings.png
│
└── .gitignore
```

The PNG images are generated when the chart feature is used. They may not exist until the application has generated its charts.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/tonysteppex/birdwatching-log-analyser.git
```

### 2. Navigate into the project folder

```bash
cd bird
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Run:

```bash
python birdwatching_logbook.py
```

Follow the menu to record observations, search your logbook, view statistics and generate charts.

## Data Storage

Observations are stored locally in `sightings.json` using JSON format.

The application loads existing records when it starts and saves new observations as they are recorded.

## Future Improvements

- Bird photographs and image attachments.
- Bird species identification using computer vision.
- Interactive data visualisation.
- Geographic mapping of bird observations.
- Integration with machine learning models for bird recognition.

## Learning Outcomes

This project provided practical experience with:

- Python variables, data types and control flow.
- Lists and dictionaries.
- Loops and conditional statements.
- Functions, parameters and return values.
- Reading and writing JSON files.
- Exception handling.
- Searching and filtering data.
- Date conversion and comparison.
- Data analysis and visualisation.
- Virtual environments and dependency management.
- Git and GitHub version control.

## Author

Tony Stephen
Product Designer and Python learner.