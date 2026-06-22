
from sqlalchemy import create_engine
from models import Base

engine = create_engine("mysql+pymysql://peter:123456@localhost:3306/test")
# create_engine建立引擎，打开一个python到数据库的连接

Base.metadata.create_all(engine)
# 我们现在发现的好处是：一切以python为准（代码即真相）
# create_all建立model中指定的表格
# orm框架帮我们在后台默默生成了create table送给数据库