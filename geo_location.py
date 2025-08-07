# google_api.py
import gspread
from oauth2client.service_account import ServiceAccountCredentials

def get_locations():
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
    client = gspread.authorize(creds)

    sheet = client.open("geo_locations").sheet1
    data = sheet.get_all_records()

    for loc in data:
        loc["Широта (lat)"] = float(loc["Широта (lat)"])
        loc["Долгота (lon)"] = float(loc["Долгота (lon)"])

    return data

get_locations()