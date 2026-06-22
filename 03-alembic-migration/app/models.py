from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True,)
    name: Mapped[str] = mapped_column(String(50), nullable=False,)
    age: Mapped[int] = mapped_column(Integer, nullable=False,)
    email: Mapped[str] = mapped_column(
        String(100),
        nullable=True,
    )

    articles: Mapped[list["Article"]] = relationship(
        # list["Article"]一个用户可以有多篇文章
        # relationship是Python对象层面的关系，下面的类才有外键
        back_populates="author",  # 和Article类里的author属性互相绑定
        cascade="all, delete-orphan",  # 级联操作，如果删除User，那么这个User下面的Article也一起删除
    )

    def __repr__(self) -> str:
        return f"User(id={self.id}, name={self.name}, age={self.age})"


class Article(Base):
    __tablename__ = "articles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True,autoincrement=True,)
    title: Mapped[str] = mapped_column(String(100),nullable=False,)
    content: Mapped[str] = mapped_column(Text,nullable=False,)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),  # 这里才是一个外键列，参数是数据库表和列名
        nullable=False,
    )

    author: Mapped[User] = relationship(
        # author这个属性对应的是一个User对象
        # ⚠️author不是数据库字段，user_id才是
        back_populates="articles",  # 表示它和User类里的articles属性互相对应
    )

    def __repr__(self) -> str:
        return f"Article(id={self.id}, title={self.title}, user_id={self.user_id})"