from sqlalchemy import Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    # 只要我们用sqlalchemy这个框架，初学者建议写一个Base类集成自DeclarativeBase
    pass

class User(Base):  # User类和users表格结构进行映射
    __tablename__ = "users"  # 表名叫做users

    id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True,)
    # 变量 = mapped_column映射到表格中的列
    # Mapped[int]表示python中这个变量的类型是int
    # Integer数据库中的整数类型，primary_key=True这列是主键,autoincrement=True自增

    name: Mapped[str] = mapped_column(String(50),nullable=False,)
    # String数据库中的字符串
    # ‼️这里的Integer为什么不写int，String为什么不写varchar，这都是这个框架的要求
    # nullable=False表示这列不允许非空

    age: Mapped[int] = mapped_column(Integer, nullable=False,)

    # 这个类整体上将一个python的类和表格名对应，将类中的变量和表格中的列对应。
    def __repr__(self) -> str:
        return f"User(id={self.id}, name={self.name}, age={self.age})"
