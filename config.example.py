import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------- DATABASE ----------
# "mysql"  -> uses MySQL Server (fill the 4 MYSQL_ values below)
# "sqlite" -> no setup needed, uses a local file (good for quick testing)
DB_TYPE = os.environ.get("DB_TYPE", "mysql")

MYSQL_HOST = "localhost"
MYSQL_USER = "root"
MYSQL_PASSWORD = "your_mysql_password"   # <-- CHANGE THIS
MYSQL_DB = "airviz"                      # created automatically

SQLITE_FILE = os.path.join(BASE_DIR, "airviz.db")

# ---------- APP ----------
SECRET_KEY = "change-this-to-any-long-random-text"
DATA_FILE = os.path.join(BASE_DIR, "data", "clean_data.csv")
