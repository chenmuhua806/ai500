from sqlalchemy import select, and_, or_, func, asc, desc
from sqlalchemy.orm import Session, joinedload

from models import Article, User


def create_user(session: Session, name: str, age: int) -> User:
    user = User(name=name, age=age)

    session.add(user)
    session.commit()
    session.refresh(user)

    return user


def get_users(session: Session) -> list[User]:
    stmt = select(User)
    users = session.execute(stmt).scalars().all()

    return list(users)


def get_user_by_id(session: Session, user_id: int) -> User | None:
    stmt = select(User).where(User.id == user_id)
    user = session.execute(stmt).scalar_one_or_none()

    return user


def create_article(
    session: Session,
    user_id: int,
    title: str,
    content: str,
) -> Article | None:
    user = get_user_by_id(session, user_id)

    if user is None:
        return None

    article = Article(
        title=title,
        content=content,
        user_id=user_id,
    )

    session.add(article)
    session.commit()
    session.refresh(article)

    return article


def get_articles(session: Session) -> list[Article]:
    stmt = select(Article)
    articles = session.execute(stmt).scalars().all()

    return list(articles)


def get_articles_by_user_id(session: Session, user_id: int) -> list[Article]:
    stmt = select(Article).where(Article.user_id == user_id)
    articles = session.execute(stmt).scalars().all()

    return list(articles)


def delete_user(session: Session, user_id: int) -> bool:
    user = get_user_by_id(session, user_id)

    if user is None:
        return False

    session.delete(user)
    session.commit()

    return True

def get_users_age_gt(session: Session, age: int) -> list[User]:
    stmt = select(User).where(User.age > age)
    users = session.execute(stmt).scalars().all()

    return list(users)


def get_users_age_between(
    session: Session,
    min_age: int,
    max_age: int,
) -> list[User]:
    stmt = select(User).where(
        and_(
            User.age >= min_age,
            User.age <= max_age,
        )
    )

    users = session.execute(stmt).scalars().all()

    return list(users)


def get_users_by_name_or_age(
    session: Session,
    name: str,
    age: int,
) -> list[User]:
    stmt = select(User).where(
        or_(
            User.name == name,
            User.age == age,
        )
    )

    users = session.execute(stmt).scalars().all()

    return list(users)


def search_users_by_name(session: Session, keyword: str) -> list[User]:
    stmt = select(User).where(User.name.like(f"%{keyword}%"))
    users = session.execute(stmt).scalars().all()

    return list(users)


def order_users_by_age_asc(session: Session) -> list[User]:
    stmt = select(User).order_by(asc(User.age))
    users = session.execute(stmt).scalars().all()

    return list(users)


def order_users_by_age_desc(session: Session) -> list[User]:
    stmt = select(User).order_by(desc(User.age))
    users = session.execute(stmt).scalars().all()

    return list(users)


def get_users_by_page(
    session: Session,
    page: int,
    page_size: int,
) -> list[User]:
    offset = (page - 1) * page_size

    stmt = (
        select(User)
        .offset(offset)
        .limit(page_size)
    )

    users = session.execute(stmt).scalars().all()

    return list(users)


def count_users(session: Session) -> int:
    stmt = select(func.count(User.id))
    total = session.execute(stmt).scalar_one()

    return total


def get_average_age(session: Session) -> float:
    stmt = select(func.avg(User.age))
    avg_age = session.execute(stmt).scalar_one()

    if avg_age is None:
        return 0.0

    return float(avg_age)


def get_articles_with_author(session: Session) -> list[tuple[Article, User]]:
    stmt = (
        select(Article, User)
        .join(User, Article.user_id == User.id)
    )

    rows = session.execute(stmt).all()

    return list(rows)


def get_users_with_articles(session: Session) -> list[User]:
    stmt = select(User).options(joinedload(User.articles))
    users = session.execute(stmt).unique().scalars().all()

    return list(users)


def get_articles_by_author_name(
    session: Session,
    author_name: str,
) -> list[Article]:
    stmt = (
        select(Article)
        .join(User, Article.user_id == User.id)
        .where(User.name == author_name)
    )

    articles = session.execute(stmt).scalars().all()

    return list(articles)


def search_articles_by_title(
    session: Session,
    keyword: str,
) -> list[Article]:
    stmt = select(Article).where(Article.title.like(f"%{keyword}%"))
    articles = session.execute(stmt).scalars().all()

    return list(articles)