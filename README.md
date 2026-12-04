# AirViz: Air Quality Data Visualization

A web application that turns air pollution numbers into easy charts and maps. Users can pick any **State / UT** and then a **District** to see the air quality values for that place. The project has **Register, Login, Admin and User** roles with a full dashboard.

Built with **Python (Flask), MySQL, Pandas, Chart.js and Leaflet**.

## Features

- Register and Login with hashed passwords
- Two roles: **Admin** and **User**
- **State / UT dropdown, then District dropdown**: the district list changes with the state
- **Dashboard**: line chart (AQI over time), bar chart (worst and best places), pie chart (days by air quality)
- **Pollutants**: PM2.5, PM10, NO2, SO2, CO and O3 compared with safe limits
- **Health Alert**: AQI category with health advice
- **Map**: districts shown as coloured dots, with a state filter
- **Compare**: compare any two places
- **Reports**: download a CSV report or print it as a PDF
- **Admin Panel**: upload a new dataset (cleaned automatically), view and delete users, make a user an admin

## Screenshots

### Register and Login
![Register](register.png)
![Login](login.png)

### Dashboard
![Dashboard](Dashborad.png)

### Pollutants
![Pollutants](pollutants.png)

### Health Alert
![Health Alert](Health_Alert.png)

### Map
![Map](Map.png)

### Compare
![Compare](compare.png)

### Reports
![Reports](Reports.png)

## Tech stack

| Part | Tool |
|---|---|
| Backend | Python, Flask |
| Database | MySQL (SQLite option for testing) |
| Data | Pandas |
| Charts | Chart.js |
| Map | Leaflet |

## How to run

1. Install **Python 3.10+** and **MySQL Server**.
2. Download or clone this project:
   ```
   git clone https://github.com/reshmika2020/air-quality-data-visualization.git
   cd air-quality-data-visualization
   ```
3. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
4. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
5. Copy `config.example.py` to `config.py`, then open `config.py` and put in your MySQL password.
   The database and tables are created automatically. To test without MySQL, set `DB_TYPE = "sqlite"`.
6. Create your admin account:
   ```
   python create_admin.py
   ```
7. Start the website:
   ```
   python app.py
   ```
8. Open **http://127.0.0.1:5000** in your browser.

## Dataset

The project reads `data/clean_data.csv`. The Admin can upload a new CSV from the Admin Panel.
The CSV needs the columns `Date`, `AQI` and `District` (or `City`). `State` is optional, and `PM2.5, PM10, NO2, SO2, CO, O3` are optional.

Example source: Kaggle, "Air Quality Data in India (2015 - 2020)".

Note: official monitoring does not cover every district in India, so the app shows the districts that are in the dataset.

## Folder structure

```
app.py               website pages, login and role checks
config.example.py    settings template (copy to config.py)
create_admin.py      creates your admin account
data.py              reads the CSV and prepares chart data
db.py                MySQL / SQLite connection
places.py            28 states + 8 UTs with districts
templates/           HTML pages
static/              CSS and JavaScript
data/                dataset
screenshots/         project screenshots
```

## Author

Reshmika, GitHub: [reshmika2020](https://github.com/reshmika2020)
