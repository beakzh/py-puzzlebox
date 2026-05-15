# py-puzzlebox

一个使用 FastAPI、SQLAlchemy 和 SQLite 编写的用户管理 API 示例项目。

## 功能

- 用户新增、查询、修改、删除
- 用户列表分页查询
- 用户名关键字搜索
- 用户名重复校验
- 统一接口响应格式
- 统一异常响应格式
- Ruff 代码格式化与检查

## 技术栈

- Python 3.12+
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- uv
- Ruff

## 快速开始

安装依赖：

```bash
uv sync
```

启动服务：

```bash
./run.sh
```

也可以直接运行：

```bash
uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

服务启动后访问：

- API 地址：http://127.0.0.1:8000
- Swagger 文档：http://127.0.0.1:8000/docs
- ReDoc 文档：http://127.0.0.1:8000/redoc

## 统一响应格式

接口成功或业务失败时，统一返回：

```json
{
  "error_code": 0,
  "msg": "",
  "data": null
}
```

字段说明：

- `error_code`：业务状态码，`0` 表示成功
- `msg`：提示信息
- `data`：响应数据

示例：

```json
{
  "error_code": 0,
  "msg": "添加成功",
  "data": null
}
```

```json
{
  "error_code": 1,
  "msg": "该用户已存在",
  "data": null
}
```

## 接口说明

### 创建用户

```http
POST /users/
```

请求体：

```json
{
  "name": "张三",
  "age": 18
}
```

### 用户列表

```http
GET /users/?page=1&page_size=10&keyword=张
```

查询参数：

- `page`：页码，默认 `1`
- `page_size`：每页数量，默认 `10`，最大 `100`
- `keyword`：用户名关键字，可选

响应数据：

```json
{
  "error_code": 0,
  "msg": "",
  "data": {
    "items": [],
    "total": 0,
    "page": 1,
    "page_size": 10
  }
}
```

### 用户详情

```http
GET /users/detail?id=1
```

### 修改用户

```http
PUT /users/
```

请求体：

```json
{
  "id": 1,
  "name": "李四",
  "age": 20
}
```

### 删除用户

```http
DELETE /users/
```

请求体：

```json
{
  "id": 1
}
```

## 代码检查

格式化代码：

```bash
uv run ruff format .
```

检查代码：

```bash
uv run ruff check .
```

自动修复可修复问题：

```bash
uv run ruff check . --fix
```

## 项目结构

```text
app/
  crud/                 数据库操作
  db/                   数据库连接和 Base
  models/               SQLAlchemy 模型
  routers/              API 路由
  schemas/              Pydantic 输入输出模型
  exception_handlers.py 全局异常处理
  main.py               FastAPI 应用入口
```

## 注意

项目默认使用 SQLite，本地数据库文件为 `test.db`，该文件不会提交到 Git。

当前项目没有接入 Alembic，`Base.metadata.create_all()` 只会创建不存在的表，不会自动修改已有表结构。如果修改了模型字段或索引，已有数据库可能需要手动删除并重新生成，或后续引入数据库迁移工具。
