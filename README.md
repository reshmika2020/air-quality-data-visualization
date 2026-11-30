# AirViz: Air Quality Data Visualization (Flask + MySQL)

A website with **Register, Login, Admin, User and Dashboard**.

## Features
- Register and Login (passwords are hashed, never saved as plain text)
- Two roles: **Admin** and **User**
- **Places:** all **28 states + 8 union territories**, each with districts. Every page has a **State** dropdown and a **District** dropdown (the district list changes with the state)
- **User:** Dashboard (line, bar, pie charts), Pollutants, Health Alert, Map (every district, filter by state), Compare two places, Reports (CSV download and Print/Save as PDF)
- **Admin:** upload a new dataset (auto-cleaned, old file backed up), see all users, delete users, make a user admin

## How to run (Windows 11, Command Prompt + venv)

1. Install **Python 3.10+** (tick "Add Python to PATH") and **MySQL Server**.
2. Unzip the project and open **Command Prompt** in the project folder:
   ```
   cd C:\Users\acer\Downloads\air_quality_project
   ```
3. Create and activate the virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
   (You will see `(venv)` at the start of the line.)
4. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
5. Open **config.py** (in Notepad or VS Code) and set `MYSQL_PASSWORD` to your MySQL root password.
   The database `airviz` and the `users` table are created automatically.
   - No MySQL? Set `DB_TYPE = "sqlite"` in config.py and it works without MySQL.
6. **Create your own admin account:**
   ```
   python create_admin.py
   ```
   It asks for your name, email and password (the password is hidden while typing).
7. Start the website:
   ```
   python app.py
   ```
8. Open **http://127.0.0.1:5000** and login with your admin email and password.

Next time, you only need: `venv\Scripts\activate` then `python app.py`.
(Or double-click **run.bat**, which does the venv steps for you.)

## Admin accounts
- There is **no default admin**. You create it yourself with `python create_admin.py`.
- To make an existing user an admin: run `python create_admin.py`, type that user's email, and answer `y`.
- Other admins can also be made from the Admin Panel (click "Make admin").

## Data: sample vs real
`data/clean_data.csv` is **SAMPLE data (made-up numbers)** for 36 states/UTs and 227 major districts, so the
project works at once. Do not show it as real pollution data.

**Real data does not exist for every district.** CPCB monitors air quality only in cities/towns that have stations
(about 400+ cities), not in all ~780 districts. The app shows whatever districts are in your CSV.

Where to get real data:
- CPCB CAAQM dashboard (download by state, city and station): https://airquality.cpcb.gov.in/ccr/
- Kaggle: "Air Quality Data in India (2015 - 2020)" (city_day.csv, station_day.csv, stations.csv)
- data.gov.in: "Real time Air Quality Index from various locations"

**CSV columns:** `Date`, `AQI` and `District` (or `City`) are needed. `State` is optional (the app guesses it for
known cities). `PM2.5, PM10, NO2, SO2, CO, O3` are optional.

To use your data: login as admin > Admin Panel > Upload new dataset. (You can also clean it first in Google Colab.)

Make new sample data again: `python make_sample_data.py`

Add more districts/states to the sample: edit **places.py**, then run `python make_sample_data.py`.
(Map dots need latitude/longitude. Districts not in places.py show in all charts but not on the map.)

## Folder structure
```
app.py          all pages (routes), login/role checks, admin actions
create_admin.py command to create your own admin account
config.py       settings: database, secret key, admin account
db.py           MySQL / SQLite connection and user queries
data.py         reads the CSV and prepares numbers for the charts
places.py       list of 28 states + 8 UTs with districts and map coordinates
make_sample_data.py  makes the sample dataset
templates/      HTML pages
static/         style.css
data/           clean_data.csv
```

## Notes
- Charts use Chart.js and the Map uses Leaflet: **internet is needed** for them to load.
- "Print / Save as PDF" on the Reports page: choose "Save as PDF" as the printer.
- Safe-limit lines on the Pollutants page use approximate Indian limits.

## Problems?
- **Access denied for user root**: wrong password in config.py.
- **Can't connect to MySQL**: start MySQL Server (Windows Services > MySQL80), or use `DB_TYPE = "sqlite"`.
- **ModuleNotFoundError**: run `pip install -r requirements.txt` again.
