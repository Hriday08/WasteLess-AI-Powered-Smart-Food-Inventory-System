import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "wasteless-secret-key")

    SQLALCHEMY_DATABASE_URI = (
        "mysql+pymysql://root:devil087@localhost/wasteless"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False