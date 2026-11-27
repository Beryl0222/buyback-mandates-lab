# 股份回购的委托额度与资金交收

提供上市公司回购委托、券商回报和银行资金流水的离线资料。各来源保留自己的标识与业务时点。

在仓库根目录使用 Python 3.11 的标准库。资料用 UTF-8 CSV 保存，空字段的含义见数据说明。

```sh
python3 inspect_inputs.py
python3 -m unittest discover -s tests -v
```

查看入口按表列出记录数及原始字段。资料测试核对文件接口和关键跨表引用。业务时点、计量单位及来源字段见[数据说明](data/README.md)。
