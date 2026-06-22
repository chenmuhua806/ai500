# 01 SQLAlchemy Basics

本模块讲解如何使用 SQLAlchemy 连接 MySQL 数据库，并通过 ORM 的方式完成基础 CRUD 操作。

---

## 1. 本节目标

完成本节课后，你应该能够理解：

- 什么是虚拟环境 venv
- PyMySQL 的作用
- SQLAlchemy 的作用
- 什么是 ORM
- Python 类如何映射到数据库表
- Python 对象如何映射到数据库表中的一行数据
- 如何使用 SQLAlchemy 创建表
- 如何使用 Session 完成增删改查

---

## 2. 虚拟环境 venv

`venv` 是 Python 自带的虚拟环境工具。

它的作用是为当前项目创建一个独立的 Python 运行环境，让不同项目之间的依赖互不影响。

创建虚拟环境：

```bash
python -m venv .venv
```

激活虚拟环境后，再安装项目需要的依赖：

```bash
pip install -r requirements.txt
```

---

## 3. PyMySQL 是什么

`PyMySQL` 是一个第三方 Python 库，用来让 Python 操作 MySQL 数据库。

如果只使用 PyMySQL，我们通常需要自己写 SQL 语句，例如：

```sql
CREATE TABLE users (...);
INSERT INTO users (...) VALUES (...);
SELECT * FROM users;
```

这种方式更接近原生 SQL，但缺点是代码和数据库结构分离，表结构、字段、SQL 语句都需要手动维护。

---

## 4. SQLAlchemy 是什么

`SQLAlchemy` 是 Python 中常用的 ORM 框架。

ORM 的全称是：

```text
Object Relational Mapping
```

中文叫：

```text
对象关系映射
```

它的作用是把 Python 中的类和对象，映射到数据库中的表和记录。

使用 ORM 之后，我们可以通过操作 Python 对象的方式来操作数据库。

ORM 框架可以帮我们自动生成部分 SQL 语句，例如：

- `CREATE TABLE`
- `INSERT`
- `SELECT`
- `UPDATE`
- `DELETE`

这样代码会更加接近真实项目开发。

---

## 5. 什么是 ORM

### 5.1 Python 类映射到数据库表结构

比如 Python 中有一个类：

```python
class Student:
    id: int
    name: str
    age: int
    sex: str
```

它可以对应数据库中的一张表：

```sql
CREATE TABLE students (
    id INT,
    name VARCHAR(20),
    age INT,
    sex VARCHAR(1)
);
```

也就是说：

```text
Python 类  →  数据库表结构
```

### 5.2 Python 对象映射到数据库表中的一行数据

比如 Python 中有两个对象：

```python
tom = Student(1, "tom", 12, "M")
jerry = Student(2, "jerry", 12, "M")
```

它们可以对应数据库表中的两行数据：

| id | name  | age | sex |
|---:|-------|----:|-----|
| 1  | tom   | 12  | M   |
| 2  | jerry | 12  | M   |

也就是说：

```text
Python 对象  →  数据库表中的一行
```

---

## 6. 什么是框架

框架可以理解为：

```text
前人优秀经验的总结，并且约束你应该如何写代码。
```

使用框架的好处是：

- 代码结构更统一
- 开发方式更规范
- 更接近真实企业项目
- 很多重复工作可以交给框架完成

SQLAlchemy 就是一个用于数据库操作的 ORM 框架。

---

## 7. 安装依赖

本模块使用 MySQL 数据库，需要安装：

```bash
pip install sqlalchemy alembic pymysql
```

---

## 8. 项目文件结构

本模块建议结构如下：

```text
01-sqlalchemy-basics/
├── database.py   # 数据库连接配置
├── models.py     # ORM 模型定义
└── crud.py       # 增删改查操作
```

---

## 9. 定义模型：models.py

建立 `models.py` 文件：

```python
from sqlalchemy import Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    # 只要使用 SQLAlchemy ORM，初学者建议先写一个 Base 类
    # 所有模型类都继承自 Base
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    name: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    age: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    def __repr__(self) -> str:
        return f"User(id={self.id}, name={self.name}, age={self.age})"
```

这个文件表示 Python 和数据库表之间的对应关系。

其中：

```python
class User(Base):
```

表示定义一个 ORM 模型类。

```python
__tablename__ = "users"
```

表示这个类对应数据库中的 `users` 表。

```python
id: Mapped[int] = mapped_column(...)
```

表示定义数据库表中的 `id` 字段。

---

## 10. 连接数据库：database.py

建立 `database.py` 文件：

```python
from sqlalchemy import create_engine

from models import Base


engine = create_engine(
    "mysql+pymysql://peter:123456@localhost:3306/test",
    echo=True,
)

# 根据 models.py 中定义的模型创建数据表
Base.metadata.create_all(engine)
```

说明：

```python
create_engine(...)
```

用于创建数据库引擎，可以理解为建立 Python 程序到数据库之间的连接。

```python
Base.metadata.create_all(engine)
```

表示根据 ORM 模型自动创建数据库表。

这里体现了 ORM 的一个重要思想：

```text
代码即真相。
```

也就是说，数据库表结构以 Python 代码中的模型定义为准。

SQLAlchemy 会根据 `models.py` 中的模型，自动生成类似下面的 SQL 语句并发送给数据库：

```sql
CREATE TABLE users (...);
```

---

## 11. 增删改查：crud.py

建立 `crud.py` 文件：

```python
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models import User


def insert(name: str, age: int) -> User:
    with Session(engine) as session:
        # Session 表示一次数据库操作的上下文
        # 使用 with 可以在操作结束后自动关闭 session

        user = User(name=name, age=age)

        # add 表示新增对象
        # SQLAlchemy 会自动生成 INSERT INTO 语句
        session.add(user)

        # commit 表示提交事务
        session.commit()

        # refresh 会把数据库中生成的新数据重新刷新到对象中
        # 例如自增主键 id
        session.refresh(user)

        return user


def get_users() -> list[User]:
    with Session(engine) as session:
        # 构造查询所有用户的 select 语句
        stmt = select(User)

        # execute 执行查询
        # scalars 得到查询出来的对象序列
        # all 一次性取出全部结果
        users = session.execute(stmt).scalars().all()

        return list(users)


def get_user_by_id(user_id: int) -> User | None:
    with Session(engine) as session:
        # 按照 id 查询用户
        stmt = select(User).where(User.id == user_id)

        # scalar_one_or_none 表示查出一个对象，或者没有结果时返回 None
        user = session.execute(stmt).scalar_one_or_none()

        return user


def update_user_age(user_id: int, new_age: int) -> User | None:
    with Session(engine) as session:
        # 先按照 id 把用户查出来
        stmt = select(User).where(User.id == user_id)
        user = session.execute(stmt).scalar_one_or_none()

        if user is None:
            return None

        # 修改 Python 对象的属性
        user.age = new_age

        # 提交事务后，修改会同步到数据库
        session.commit()

        # 刷新对象状态
        session.refresh(user)

        return user


def delete_user(user_id: int) -> bool:
    with Session(engine) as session:
        # 先按照 id 把用户查出来
        stmt = select(User).where(User.id == user_id)
        user = session.execute(stmt).scalar_one_or_none()

        if user is None:
            return False

        # 删除对象
        session.delete(user)

        # 提交事务后，数据库中的记录被删除
        session.commit()

        return True
```

---

## 12. CRUD 是什么

CRUD 代表数据库中最基础的四种操作：

| 缩写 | 英文 | 中文 |
|---|---|---|
| C | Create | 新增 |
| R | Read | 查询 |
| U | Update | 修改 |
| D | Delete | 删除 |


---

## 13. Session 是什么

`Session` 表示一次数据库操作的上下文。

可以把它理解为 Python 程序和数据库之间的一次会话。

常见操作包括：

```python
session.add(user)
session.commit()
session.refresh(user)
session.delete(user)
session.execute(stmt)
```

使用：

```python
with Session(engine) as session:
```

的好处是代码执行结束后，`session` 会自动关闭。

---

## 14. ORM 的核心思想

SQLAlchemy ORM 的核心思想是：

```text
一切以 Python 对象为准。
```

例如：

```python
user.age = new_age
session.commit()
```

这段代码并没有手写 SQL：

```sql
UPDATE users SET age = ... WHERE id = ...;
```

但是 SQLAlchemy 会根据对象的变化，自动生成对应的 SQL，并提交给数据库执行。

也就是说：

```text
对象变化 → 提交事务 → 数据库变化
```

---

## 15. 本节重点总结

本节课重点掌握：

- PyMySQL 可以让 Python 操作 MySQL
- SQLAlchemy 是 Python 常用 ORM 框架
- ORM 可以把 Python 类映射到数据库表
- ORM 可以把 Python 对象映射到数据库表中的一行
- `Base` 是所有模型类的基础
- `User` 类对应数据库中的 `users` 表
- `engine` 负责连接数据库
- `Session` 负责执行数据库操作
- `commit()` 用来提交事务
- `refresh()` 用来刷新数据库生成的新值
- CRUD 代表新增、查询、修改、删除

---

## 16. 运行方式

先安装依赖：

```bash
pip install -r requirements.txt
```

然后运行 CRUD 文件：

```bash
python 01-sqlalchemy-basics/crud.py
```

如果在 PyCharm 中运行，可以直接右键 `crud.py`，选择 Run。
