# pairwise-local-db-migration

## 领域

应用开发

## 主题

本地数据库版本迁移

## 说明

迁移按事务原子、旧结构按兼容读、降级按保留旧表。

## 目录

- `mobile/__init__.py`
- `mobile/dbmigrate.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_dbmigrate.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
