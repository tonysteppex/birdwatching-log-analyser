from datetime import datetime

def convert_date(date_text):
    converted_date = datetime.strptime(date_text, "%d-%m-%Y")
    return converted_date

result = convert_date("12-11-2026")
print(result)