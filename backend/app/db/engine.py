
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from app.core.config import settings


database_url = URL.create(
    drivername="mysql+pymysql",
    username=settings.MYSQL_USER,
    password=settings.MYSQL_PASSWORD,
    host=settings.MYSQL_HOST,
    port=settings.MYSQL_PORT,
    database=settings.MYSQL_DATABASE,
)


engine = create_engine(
    database_url,
    pool_pre_ping=True,
    echo=settings.APP_ENV == "development"
)
