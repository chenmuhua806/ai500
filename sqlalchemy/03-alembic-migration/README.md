# Alembic管理数据库版本

1. 安装
```bash
alembic init alembic```

2. 修改配置文件
打开alembic.ini
找到```ini
sqlalchemy.url = driver://user:pass@localhost/dbname```
修改为自己的
```ini
sqlalchemy.url = mysql+pymysql://peter:123456@localhost:3306/test```

3. 和models连接
之后打开alembic/env.py
找到
```python
target_metadata = None```
修改为自己的
```python
from app.models import Base
target_metadata = Base.metadata```
主要是为了让alembic知道我们自己的模型在什么地方

4. 去掉早期database代码
然后修改database.py，里面的建立表格，删除建立表格等就可以去掉了
也就是说，现在我们彻底让Alembic负责建表和改表
记得此时删除之前建立的两个表

5. 迁移
之后我们就可以生成第一次迁移文件了
alembic revision --autogenerate -m "create users and articles tables"
这时，我们会在alembic/versions/xxxx_create_users_and_articles_tables.py看到这个文件
此时就可以真正执行迁移操作了
alembic upgrade head
之后我们会看到数据库中建立了对应的表格，同时也会多一个alembic_version，这是版本管理，不用理会

6. 修改操作
为了更好的演示迁移，我们可以在models.py加入一个新的行
email: Mapped[str] = mapped_column(
    String(100),
    nullable=True,
)
然后执行
alembic revision --autogenerate -m "add email to users"
alembic upgrade head
此时我们会发现users表格中多了列

7. 常用命令
- alembic downgrade -1  # 回滚上一次迁移
- alembic upgrade head  # 回到最新
- alembic history         # 查看历史
- alembic current         # 查看当前版本



