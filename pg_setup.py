
import os

from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate
from sqlalchemy.engine import make_url

from models import db, Contact, User

load_dotenv()

app = Flask(__name__)

database_url = os.environ["DATABASE_URL"]

url = make_url(database_url)

if (
    url.database != "careconnect_db"
    or url.username != "careconnect_user"
    or url.host not in ("localhost", "127.0.0.1")
):
    raise RuntimeError(
        "Unsafe database target."
    )

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

migrate = Migrate(app, db)
