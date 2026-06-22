from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models import Base

DATABASE_URL = "mysql+pymysql://peter:123456@localhost:3306/test"

engine = create_engine(
    DATABASE_URL,
    echo=True,  # 把SQLAlchemy自动生成的SQL语句打印出来
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)

# def create_tables() -> None:
#     Base.metadata.create_all(bind=engine, checkfirst=True,)  # 表格不存在就建立，存在什么也不做
#
# def reset_tables() -> None:
#     Base.metadata.drop_all(engine)
#     Base.metadata.create_all(engine)