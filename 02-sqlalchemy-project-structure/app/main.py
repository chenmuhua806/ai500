from crud import (
    create_article,
    create_user,
    get_articles,
    get_articles_by_user_id,
    get_users,
)
from database import SessionLocal, create_tables


def main() -> None:
    create_tables()

    with SessionLocal() as session:
        user1 = create_user(session, name="tom", age=18)
        user2 = create_user(session, name="jerry", age=20)

        print(user1)
        print(user2)

        article1 = create_article(
            session,
            user_id=user1.id,
            title="SQLAlchemy 入门",
            content="这是 Tom 写的第一篇文章",
        )

        article2 = create_article(
            session,
            user_id=user1.id,
            title="ORM 是什么",
            content="ORM 是对象关系映射",
        )

        article3 = create_article(
            session,
            user_id=user2.id,
            title="MySQL 基础",
            content="这是 Jerry 写的文章",
        )

        print(article1)
        print(article2)
        print(article3)

        users = get_users(session)
        print(users)

        articles = get_articles(session)
        print(articles)

        tom_articles = get_articles_by_user_id(session, user1.id)
        print(tom_articles)


if __name__ == "__main__":
    main()