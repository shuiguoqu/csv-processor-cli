# CSV Processor CLI

一个简单的 CSV 文件命令行处理工具，支持查看、过滤、排序和统计功能。

## 功能

- `info` - 查看 CSV 文件基本信息（行数、列数、列名）
- `filter` - 按条件过滤数据行
- `sort` - 按指定列排序
- `stats` - 对数值列进行统计分析（均值、中位数、最大最小值）
- `search` - 按关键字搜索

## 使用方法

```bash
python csv_tool.py info data.csv
python csv_tool.py filter data.csv --column age --op gt --value 30
python csv_tool.py sort data.csv --column name --order asc
python csv_tool.py stats data.csv --column salary
python csv_tool.py search data.csv --keyword "张"
```

## 依赖

- Python 3.8+
- 无需额外安装第三方库
