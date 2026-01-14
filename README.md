# 简单的 MongoDB 连接示例

准备工作：

- 在环境变量中设置 `MONGO_URI`，例如：

```
export MONGO_URI="mongodb://user:password@host:27017"
```

- 可选：设置 `MONGO_DB`（默认 `test`）和 `MONGO_COLLECTION`（默认 `demo_collection`）。

安装依赖：

```bash
pip install -r requirements.txt
```

运行示例：

```bash
python mongo_connect.py
```

该脚本会连接到指定的 MongoDB，往集合中插入一个示例文档并打印查询结果。
# mangodb-connection-demo
