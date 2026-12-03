BIRDWATCHING LOGBOOK v0.1
01 RECORD A BIRD SIGHTING
the program should ask three questions:
a. what bird did you observe?
b. where did you see it?
c. when did you see it?

Attempt:
bird = input("What bird did you observe today? ")
print(f"You observed a {bird}!")

location = input("Where did you observe the bird? ")
print(f"You observed the {bird} at {location}.")

date = input("What date did you observe the bird? ")
print(f"You observed the {bird} at {location} on {date}.")

Better presentation attempt:
.strip() removes accidental spaces at the beginning and end of an answer. For example, entering three spaces won't count as meaningful information.

don't need str() around your text or f-strings. print() already knows how to display them.

if/else Allows your program to make decisions.

^ means centre the text.
30 means use a total width of 30 characters.

Nested conditions: You can put an if statement inside an else block.

Next feature: v0.2
Think about birdwatching observations. Instead of displaying one bird and losing the information when the program ends, i want to keep several observations together.
List :birds = ["Pied Crow", "Village Weaver", "Common Bulbul"]
The application should continue accepting observations when the answer is yes and stop when the answer is no.

Three Python concepts will make this possible:
a. while loop: Allows users to keep entering sightings.
b. Lists: Hold multiple sightings together.
c. Dictionaries: Store each sighting's bird, location and date as related information.

lower(). It converts the answer to lowercase, so YES, Yes and yes are treated consistently.

len() that counts how many items are in a list.
.append() that adds an item to an existing list.
break: Stops the loop when requested.
Dictionaries to store each observation as a complete record.
Key identifies the information, while the value contains the actual information.
sightings = [] Creates an empty list
while True: Keeps the application running
{...}: Creates an observation dictionary
for sighting in sightings: Goes through every observation.
len(sightings): Counts the observations.

####Saving observations with JSON (JavaScript Object Notation)
##Persistent data storage
1. open(): Opens or creates a file
2. "w": Opens the file for writing, replacing its previous contents.
3. encoding="utf-8": Supports a wide range of characters
4. with: Manages the file and closes it automatically
5. json.dump(): Converts and writes Python data into JSON
6. indent=4: Makes the JSON easier to read
7. "r" means read mode.
8. json.load() converts the JSON information back into Python lists and dictionaries.
9. Why the try and except?
The first time you run the program, sightings.json won't exist. Python would normally produce a FileNotFoundError.
We use except to handle that situation and start with an empty list instead.
10. .get() allows you to provide a default value when a key doesn't exist.

###Functions (Functions allow us to separate these operations into reusable blocks.)
Code organisation
1. def: Tells Python you're defining a function
2. greet_user: Function name
3. (): Holds optional information passed into the function
4. : - Starts the function body
5. greet_user(): Calls or executes the function
6. Indented code: Instructions belonging to the function.
7. return sends information back so you can use it elsewhere in your program.

####Functions with multiple parameters
multiple parameters, arguments and variable scope. These three concepts help us turn the Birdwatching Logbook into a properly organised application.
1. Local variable: Exists inside the function where it was created.
2. Global variable: Can be accessed throughout the module.
3. A. Creating a dictionary inside a function
The dictionary stores all five pieces of information together.
B. Returning the dictionary
return sighting sends the complete dictionary back to the calling code.
C. Storing the result: sighting = record_bird(...)

###Default parameters in Python
1. A default parameter is a parameter that already has a value if you don't provide one when calling the function.
2. Python uses "Unknown" whenever you don't provide a value for either field.
3. Parameters with default values must come after parameters without default values.

###Refactoring the Birdwatching Logbook
1. Functions allow us to give each responsibility its own place.
2. A function can receive an entire list as an argument.

###Searching by bird name
1. in that checks whether one value exists inside another.
2. results = [] creates an empty list to store matching observations.
3. for sighting in sightings: checks each observation in your logbook.
4. .lower() converts both names to lowercase, so KINGFISHER and Kingfisher are treated as the same name.
5. == checks whether the bird names match exactly.
6. .append(sighting) adds matching observations to the results.
7. return results gives back the list of matches.

###Working with dates in Python (date-range filtering)
1. Python's datetime module solves this by allowing us to convert date strings into dates Python can compare. (from datetime import datetime).
2. use datetime.strptime() to convert a date written as text into a date Python can understand.
3. %d - Day, %m - Month, %Y - Year. 
4. date_text receives the string.
5. return converted_date sends that object back.
6. result receives the returned value.