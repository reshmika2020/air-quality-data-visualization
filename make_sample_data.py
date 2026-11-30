"""Makes SAMPLE data (made-up numbers) for every state and union territory in places.py.
Run:  python make_sample_data.py     ->  writes data/clean_data.csv
Replace it with real data from the Admin Panel when you have it."""
import numpy as np
import pandas as pd
import places

rng = np.random.default_rng(7)
dates = pd.date_range("2019-01-01", "2020-12-31", freq="3D")
doy = dates.dayofyear.values
frames = []
for state, (base, districts) in places.STATES.items():
    north = base >= 150                      # northern plains: strong winter peak
    amp = 0.55 if north else 0.30
    for name, lat, lon in districts:
        b = base * rng.uniform(0.8, 1.2)
        season = 1 + amp * np.cos((doy - 5) / 365.25 * 2 * np.pi)
        aqi = np.clip(b * season + rng.normal(0, b * 0.12, len(dates)), 15, 480).round()
        n = len(dates)
        df = pd.DataFrame({
            "State": state, "District": name, "Date": dates.strftime("%Y-%m-%d"),
            "PM2.5": (aqi * 0.50 * rng.uniform(.8, 1.2, n)).round(2),
            "PM10": (aqi * 0.95 * rng.uniform(.8, 1.2, n)).round(2),
            "NO2": (20 + aqi * 0.18 * rng.uniform(.7, 1.3, n)).round(2),
            "SO2": (8 + aqi * 0.04 * rng.uniform(.7, 1.3, n)).round(2),
            "CO": (0.4 + aqi * 0.006 * rng.uniform(.7, 1.3, n)).round(2),
            "O3": (25 + aqi * 0.15 * rng.uniform(.7, 1.3, n)).round(2),
            "AQI": aqi})
        for c in ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]:
            df.loc[rng.random(n) < 0.04, c] = np.nan      # some missing values, like real data
        frames.append(df)
out = pd.concat(frames)
out.to_csv("data/clean_data.csv", index=False)
print(out.shape, out["State"].nunique(), "states/UTs,", out["District"].nunique(), "districts")
