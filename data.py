"""All dataset (CSV) work: loading, cleaning and preparing numbers for charts."""
import os
import numpy as np
import pandas as pd
import config
import places

POLLUTANTS = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]
# Approximate Indian 24-hour limits (CO and O3 are 8-hour limits), used for the "safe limit" lines
LIMITS = {"PM2.5": 60, "PM10": 100, "NO2": 80, "SO2": 80, "CO": 2, "O3": 100}
UNITS = {"PM2.5": "ug/m3", "PM10": "ug/m3", "NO2": "ug/m3", "SO2": "ug/m3", "CO": "mg/m3", "O3": "ug/m3"}

# (upper limit, name, colour)
BUCKETS = [
    (50, "Good", "#22c55e"),
    (100, "Satisfactory", "#a3e635"),
    (200, "Moderate", "#facc15"),
    (300, "Poor", "#f97316"),
    (400, "Very Poor", "#ef4444"),
    (10 ** 9, "Severe", "#7f1d1d"),
]
BUCKET_NAMES = [b[1] for b in BUCKETS]

ADVICE = {
    "Good": ["Air is clean. Enjoy outdoor activities.", "Good day for a walk or sports."],
    "Satisfactory": ["Air is acceptable for most people.", "Very sensitive people may feel slight discomfort."],
    "Moderate": ["People with asthma or heart problems should take care.",
                 "Reduce long outdoor exercise.", "Keep your medicines with you."],
    "Poor": ["Wear a mask (N95) outside.", "Avoid heavy outdoor exercise.", "Children and elders should limit time outside."],
    "Very Poor": ["Wear an N95 mask outside.", "Avoid morning walks and outdoor exercise.",
                  "Keep windows closed, use an air purifier.", "Children and elders should stay indoors."],
    "Severe": ["Health emergency: stay indoors.", "Use an air purifier and keep windows closed.",
               "Wear an N95 mask if you must go out.", "Meet a doctor if you feel breathing trouble."],
}


def bucket(aqi):
    for limit, name, _ in BUCKETS:
        if aqi <= limit:
            return name
    return "Severe"


def color_for(aqi):
    for limit, _, color in BUCKETS:
        if aqi <= limit:
            return color
    return BUCKETS[-1][2]


_cache = {"mtime": None, "df": None, "places": None}


def load():
    """Read and clean the CSV (re-reads automatically when the file changes).

    Needs: Date, AQI and District (or City). State is optional (guessed if missing)."""
    path = config.DATA_FILE
    mtime = os.path.getmtime(path)
    if _cache["mtime"] == mtime and _cache["df"] is not None:
        return _cache["df"]
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    if "District" not in df.columns:
        if "City" not in df.columns:
            raise ValueError("CSV needs a District (or City) column")
        df["District"] = df["City"]
    if "State" not in df.columns:
        df["State"] = df["District"].map(places.guess_state)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["AQI"] = pd.to_numeric(df["AQI"], errors="coerce")
    df = df.dropna(subset=["State", "District", "Date", "AQI"]).copy()
    df["State"] = df["State"].astype(str).str.strip()
    df["District"] = df["District"].astype(str).str.strip()
    for p in POLLUTANTS:
        df[p] = pd.to_numeric(df[p], errors="coerce") if p in df.columns else np.nan
    df["Bucket"] = df["AQI"].apply(bucket)
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    df = df.sort_values("Date")
    _cache.update(mtime=mtime, df=df, places={
        s: sorted(g["District"].unique().tolist()) for s, g in df.groupby("State")})
    return df


def places_dict():
    """{state: [districts]} taken from the dataset itself."""
    load()
    return _cache["places"]


def info():
    df = load()
    return dict(rows=int(len(df)), states=int(df["State"].nunique()),
                districts=int(df.groupby(["State", "District"]).ngroups),
                start=df["Date"].min().strftime("%d %b %Y"), end=df["Date"].max().strftime("%d %b %Y"))


def default_state():
    p = places_dict()
    return "Delhi" if "Delhi" in p else sorted(p)[0]


def valid_place(state, district):
    """Return a safe (state, district); 'All' means the whole India / whole state."""
    p = places_dict()
    if state not in p:
        return "All", "All"
    return state, (district if district in p[state] else "All")


def label(state, district):
    if state == "All":
        return "All India"
    return state if district == "All" else f"{district}, {state}"


def _pick(df, state, district):
    if state == "All":
        return df
    df = df[df["State"] == state]
    return df if district == "All" else df[df["District"] == district]


def dashboard_data(state, district):
    df = load()
    sub = _pick(df, state, district)
    if state == "All":
        group, scope, noun = "State", df, "state"
        bar_title = "Average AQI by state / UT"
    else:
        group, scope, noun = "District", df[df["State"] == state], "district"
        bar_title = f"Average AQI by district in {state}"
    by = scope.groupby(group)["AQI"].mean().round(1).sort_values(ascending=False)
    monthly = sub.groupby("Month")["AQI"].mean().round(1)
    pie = sub["Bucket"].value_counts().reindex(BUCKET_NAMES, fill_value=0)
    return dict(
        avg=round(float(sub["AQI"].mean()), 1),
        noun=noun, worst=by.index[0], best=by.index[-1], bar_title=bar_title,
        poor_pct=round(float((sub["AQI"] > 200).mean() * 100), 1),
        line_labels=monthly.index.tolist(), line_values=monthly.values.tolist(),
        line_colors=[color_for(v) for v in monthly.values],
        bar_labels=by.index.tolist(), bar_values=by.values.tolist(),
        bar_colors=[color_for(v) for v in by.values],
        pie_labels=pie.index.tolist(), pie_values=[int(v) for v in pie.values],
        pie_colors=[b[2] for b in BUCKETS],
    )


def _recent(sub, days):
    return sub[sub["Date"] > sub["Date"].max() - pd.Timedelta(days=days)]


def pollutant_data(state, district):
    sub = _pick(load(), state, district)
    recent = _recent(sub, 30)
    rows = []
    for p in POLLUTANTS:
        v = recent[p].mean()
        if pd.isna(v):
            rows.append(dict(name=p, value=None, limit=LIMITS[p], unit=UNITS[p], pct=0, status="No data", color="#64748b"))
            continue
        pct = round(v / LIMITS[p] * 100)
        status = "Safe" if pct <= 100 else "Above limit" if pct <= 150 else "Very high"
        color = "#22c55e" if pct <= 100 else "#f97316" if pct <= 150 else "#ef4444"
        rows.append(dict(name=p, value=round(float(v), 1), limit=LIMITS[p], unit=UNITS[p], pct=int(pct), status=status, color=color))
    return dict(rows=rows, until=sub["Date"].max().strftime("%d %b %Y"))


def alert_data(state, district):
    sub = _pick(load(), state, district)
    last = sub["Date"].max()
    aqi = int(round(float(sub[sub["Date"] == last]["AQI"].mean())))
    name = bucket(aqi)
    recent = _recent(sub, 7)
    ratios = {p: recent[p].mean() / LIMITS[p] for p in POLLUTANTS if not pd.isna(recent[p].mean())}
    main = max(ratios, key=ratios.get) if ratios else "N/A"
    return dict(aqi=aqi, bucket=name, color=color_for(aqi), advice=ADVICE[name],
                main=main, date=last.strftime("%d %b %Y"), danger=aqi > 200)


def map_data():
    df = load()
    recent = df[df["Date"] > df["Date"].max() - pd.Timedelta(days=30)]
    pts = []
    for (st, di), v in recent.groupby(["State", "District"])["AQI"].mean().items():
        xy = places.coords_for(st, di)
        if not xy:
            continue
        pts.append(dict(state=st, district=di, lat=xy[0], lon=xy[1], aqi=round(float(v)),
                        bucket=bucket(v), color=color_for(v)))
    states = recent.groupby("State")["AQI"].mean().round().sort_values(ascending=False)
    state_avgs = [dict(state=s, aqi=int(v), color=color_for(v)) for s, v in states.items()]
    return pts, state_avgs


def compare_data(a, b):
    df = load()
    da, db_ = _pick(df, *a), _pick(df, *b)
    ma = da.groupby("Month")["AQI"].mean().round(1)
    mb = db_.groupby("Month")["AQI"].mean().round(1)
    months = sorted(set(ma.index) | set(mb.index))
    cl = lambda s: [float(s[m]) if m in s.index else None for m in months]
    return dict(labels=months, a=cl(ma), b=cl(mb),
                avg_a=round(float(da["AQI"].mean()), 1), avg_b=round(float(db_["AQI"].mean()), 1),
                name_a=label(*a), name_b=label(*b))


def report_subset(state, district, months):
    df = _pick(load(), state, district)
    if months and months > 0:
        df = df[df["Date"] > df["Date"].max() - pd.DateOffset(months=months)]
    return df


def report_data(state, district, months):
    sub = report_subset(state, district, months)
    monthly = sub.groupby("Month")["AQI"].mean().round(1)
    table = [dict(month=m, aqi=float(v), bucket=bucket(v), color=color_for(v)) for m, v in monthly.items()]
    return dict(avg=round(float(sub["AQI"].mean()), 1), days=int(len(sub)),
                worst_month=monthly.idxmax(), worst_val=float(monthly.max()),
                best_month=monthly.idxmin(), best_val=float(monthly.min()), table=table)


def report_csv(state, district, months):
    sub = report_subset(state, district, months)
    cols = ["State", "District", "Date"] + POLLUTANTS + ["AQI", "Bucket"]
    return sub[cols].to_csv(index=False, date_format="%Y-%m-%d")
