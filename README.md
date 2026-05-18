# py-puzzlebox

一个基于 FastAPI、SQLAlchemy 和 MySQL 的用户管理 API 示例项目。

项目主要用于练习 Python Web 后端开发，包含用户的新增、查询、修改、删除、分页搜索、统一响应格式和基础异常处理。

## 技术栈

- FastAPI
- SQLAlchemy
- Pydantic
- MySQL
- uv
- Ruff

## 数据库

项目默认连接本地 MySQL：

```text
mysql+pymysql://root:password@127.0.0.1:3306/py_puzzlebox?charset=utf8mb4
```

启动前需要先创建数据库：

```sql
CREATE DATABASE py_puzzlebox DEFAULT CHARACTER SET utf8mb4;
```

也可以通过环境变量指定数据库地址：

```bash
export DATABASE_URL="mysql+pymysql://用户名:密码@127.0.0.1:3306/py_puzzlebox?charset=utf8mb4"
```

## 启动

```bash
uv sync
./run.sh
```

启动后访问：

- http://127.0.0.1:8000
- http://127.0.0.1:8000/docs
