from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models import User

def insert(name: str, age: int) -> User:
    with Session(engine) as session:
        # Session(会话)表示一次数据库操纵的上下文
        # 用with的原因是session用完后自动调用close关闭这个上下文
        user = User(name=name, age=age)  # 创建User类的对象
        session.add(user)  # add表示插入，即自动生成insert into xxx给数据库
        session.commit()   # 提交事务
        session.refresh(user)  # 只有真正插入表格，主键的自增才能完成，才能将其回填到user对象中
        return user


def get_users() -> list[User]:
    with Session(engine) as session:
        stmt = select(User)  # 构造查询所有用户的select(类)语句
        # 上面的句子类似于stat = "select * from users"
        # execute执行
        # scalars得到一个查询出来的对象序列(集合)
        scalars = session.execute(stmt).scalars()
        users = scalars.all() # all将其一下全部取出
        return list(users)
        # users = session.execute(stmt).scalars().all()  # 执行语句得到结果

def get_user_by_id(user_id: int) -> User | None:
    with Session(engine) as session:
        stmt = select(User).where(User.id == user_id) # where(类名.变量名)
        # 上面类似于stmt = select * from users where id=user_id
        user = session.execute(stmt).scalar_one_or_none()
        # scalar_one_or_none查出一个(scalar one)或者一个都查不出来(or none)
        return user

# update users set age = XXX where id = XXX;
def update_user_age(user_id: int, new_age: int) -> User | None:
    with Session(engine) as session:
        stmt = select(User).where(User.id == user_id)
        user = session.execute(stmt).scalar_one_or_none()
        # 以上两行是先按照id把用户查出来

        user.age = new_age  # 将参数中要修改的新的年龄修改为刚查出来的user对象中
        session.commit()    # 让修改过后的user生效，反馈到数据库中
        session.refresh(user)

        return user


def delete_user(user_id: int):
    with Session(engine) as session:
        stmt = select(User).where(User.id == user_id)
        user = session.execute(stmt).scalar_one_or_none()
        # 以上两行先按照id将用户对象查出来
        session.delete(user)    # 删除
        session.commit()

# ORM框架一切以对象为准，只要对象变化，就应该反馈到数据库中
