import os
import shutil
from datetime import datetime
from functools import wraps

import pandas as pd
from flask import (Flask, Response, flash, redirect, render_template,
                   request, session, url_for)
from werkzeug.security import check_password_hash, generate_password_hash

import config
import data
import db

app = Flask(__name__)
app.secret_key = config.SECRET_KEY


# ---------------- helpers ----------------
def login_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please login first.", "error")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapper


def admin_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if session.get("role") != "admin":
            flash("Admin access only.", "error")
            return redirect(url_for("dashboard"))
        return view(*args, **kwargs)
    return wrapper


def pick_place(prefix="", default_state="All"):
    """Read ?state=...&district=... from the URL and make them safe."""
    state = request.args.get(prefix + "state", default_state)
    district = request.args.get(prefix + "district", "All")
    return data.valid_place(state, district)


@app.context_processor
def inject_places():
    if "user_id" in session:
        return {"places": data.places_dict(), "place_label": data.label}
    return {}


# ---------------- auth ----------------
@app.route("/")
def index():
    return redirect(url_for("dashboard" if "user_id" in session else "login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")
        if not name or not email or not password:
            flash("Please fill all the fields.", "error")
        elif "@" not in email:
            flash("Enter a valid email.", "error")
        elif len(password) < 6:
            flash("Password must be at least 6 characters.", "error")
        elif password != confirm:
            flash("Passwords do not match.", "error")
        elif db.get_user_by_email(email):
            flash("This email is already registered.", "error")
        else:
            db.create_user(name, email, generate_password_hash(password), "user")
            flash("Registration successful! Please login.", "success")
            return redirect(url_for("login"))
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = db.get_user_by_email(email)
        if user and check_password_hash(user["password"], password):
            session.clear()
            session.update(user_id=user["id"], name=user["name"], role=user["role"])
            flash(f"Login successful. Role: {user['role'].upper()}", "success")
            return redirect(url_for("admin" if user["role"] == "admin" else "dashboard"))
        flash("Wrong email or password.", "error")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


# ---------------- user pages ----------------
@app.route("/dashboard")
@login_required
def dashboard():
    state, district = pick_place()
    return render_template("dashboard.html", d=data.dashboard_data(state, district),
                           state=state, district=district)


@app.route("/pollutants")
@login_required
def pollutants():
    state, district = pick_place(default_state=data.default_state())
    return render_template("pollutants.html", d=data.pollutant_data(state, district),
                           state=state, district=district)


@app.route("/alert")
@login_required
def alert():
    state, district = pick_place(default_state=data.default_state())
    return render_template("alert.html", d=data.alert_data(state, district),
                           state=state, district=district)


@app.route("/map")
@login_required
def map_view():
    points, state_avgs = data.map_data()
    return render_template("map.html", points=points, state_avgs=state_avgs, buckets=data.BUCKETS)


@app.route("/compare")
@login_required
def compare():
    p = data.places_dict()
    states = sorted(p)
    first = data.default_state()
    second = next((s for s in ("Tamil Nadu", "Kerala", "Karnataka") if s in p and s != first),
                  next((s for s in states if s != first), first))
    a = pick_place("a_", first)
    b = pick_place("b_", second)
    return render_template("compare.html", d=data.compare_data(a, b), a=a, b=b)


PERIODS = {"3": "Last 3 months", "6": "Last 6 months", "12": "Last 12 months", "0": "All data"}


def pick_period():
    period = request.args.get("period", "12")
    return period if period in PERIODS else "12"


@app.route("/reports")
@login_required
def reports():
    state, district = pick_place()
    period = pick_period()
    return render_template("reports.html", d=data.report_data(state, district, int(period)),
                           state=state, district=district, period=period, periods=PERIODS,
                           now=datetime.now().strftime("%d %b %Y, %I:%M %p"))


@app.route("/reports/download")
@login_required
def download_report():
    state, district = pick_place()
    period = pick_period()
    csv_text = data.report_csv(state, district, int(period))
    name = data.label(state, district).lower().replace(", ", "_").replace(" ", "_")
    return Response(csv_text, mimetype="text/csv",
                    headers={"Content-Disposition": f"attachment; filename=aqi_report_{name}.csv"})


# ---------------- admin ----------------
@app.route("/admin")
@login_required
@admin_required
def admin():
    users = db.list_users()
    return render_template("admin.html", users=users, info=data.info())


@app.route("/admin/upload", methods=["POST"])
@login_required
@admin_required
def admin_upload():
    file = request.files.get("file")
    if not file or not file.filename.lower().endswith(".csv"):
        flash("Please choose a .csv file.", "error")
        return redirect(url_for("admin"))
    try:
        df = pd.read_csv(file)
        df.columns = [c.strip() for c in df.columns]
        missing = [c for c in ("Date", "AQI") if c not in df.columns]
        if missing:
            raise ValueError("Missing columns: " + ", ".join(missing))
        if "District" not in df.columns and "City" not in df.columns:
            raise ValueError("Missing column: District (or City)")
        place_col = "District" if "District" in df.columns else "City"
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["AQI"] = pd.to_numeric(df["AQI"], errors="coerce")
        before = len(df)
        df = df.dropna(subset=[place_col, "Date", "AQI"])
        if df.empty:
            raise ValueError("No valid rows found after cleaning.")
        if os.path.exists(config.DATA_FILE):
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            shutil.copy(config.DATA_FILE, config.DATA_FILE.replace("clean_data.csv", f"backup_{stamp}.csv"))
        df.to_csv(config.DATA_FILE, index=False)
        flash(f"Dataset uploaded and cleaned: {len(df)} rows kept, {before - len(df)} bad rows removed.", "success")
    except Exception as e:
        flash(f"Upload failed: {e}", "error")
    return redirect(url_for("admin"))


@app.route("/admin/users/<int:user_id>/delete", methods=["POST"])
@login_required
@admin_required
def admin_delete(user_id):
    if user_id == session["user_id"]:
        flash("You cannot delete your own account.", "error")
    else:
        db.delete_user(user_id)
        flash("User deleted.", "success")
    return redirect(url_for("admin"))


@app.route("/admin/users/<int:user_id>/role", methods=["POST"])
@login_required
@admin_required
def admin_role(user_id):
    if user_id == session["user_id"]:
        flash("You cannot change your own role.", "error")
    else:
        user = db.get_user(user_id)
        if user:
            db.set_role(user_id, "user" if user["role"] == "admin" else "admin")
            flash("Role updated.", "success")
    return redirect(url_for("admin"))


# ---------------- start ----------------
def setup():
    try:
        db.init_db()
        if not db.has_admin():
            print("\nNOTE: No admin account yet. Create one with:  python create_admin.py\n")
    except Exception as e:
        print("\nCould not set up the database:", e)
        print("-> Check MySQL is running and the password in config.py is correct.")
        print("-> Or set DB_TYPE = 'sqlite' in config.py to test without MySQL.\n")
        raise SystemExit(1)


setup()

if __name__ == "__main__":
    app.run(debug=True)
