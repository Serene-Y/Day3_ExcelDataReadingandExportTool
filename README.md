# Day3 - Excel Data Reading and Export Tool

一个基于 Python + Pandas 的 Excel 数据读取、处理与导出工具。

---

## 项目介绍

本项目实现了对 Excel 学生成绩数据的自动化处理：

- 读取指定 Excel 文件
- 查看指定行数据
- 使用 Pandas 进行数据处理
- 自动计算每位学生各科平均成绩
- 新增平均分字段
- 导出处理后的 Excel 文件

通过该项目练习 Python 在实际数据处理中的基础应用。

---

## 技术栈

- Python
- Pandas
- Excel 文件处理
- openpyxl

---

## 项目结构

```
Day3_Excel Data Reading and Export Tool
│
├── main.py
│
├── text_folder
│   ├── student_scores.xlsx
│   └── student_scores_result.xlsx
│
└── README.md
```

---

## 实现流程

### 1. 读取 Excel 文件

使用 Pandas 读取指定 Excel 文件：

```python
pd.read_excel()
```

---

### 2. 数据查看与处理

通过 DataFrame 对 Excel 数据进行操作：

- 查看指定行数据
- 选择成绩数据列
- 对数据进行计算处理

---

### 3. 计算平均成绩

选择学生各科成绩：

```python
df.iloc[:,1:4]
```

计算每行平均值：

```python
mean(axis=1)
```

并将结果添加到新的列：

```python
df["平均数"]
```

---

### 4. 导出处理后的 Excel 文件

使用 Pandas 保存新的 Excel 文件：

```python
df.to_excel()
```

---

## 运行效果

原始数据：

|姓名|数学|英语|计算机|
|-|-|-|-|
|张三|85|90|95|
|李四|70|80|88|

处理后：

|姓名|数学|英语|计算机|平均数|
|-|-|-|-|-|
|张三|85|90|95|90.00|
|李四|70|80|88|79.33|

---

## 项目收获

通过本项目学习：

- Pandas DataFrame 基础操作
- Excel 文件读取与保存
- 数据筛选与计算
- 新增数据列
- 函数封装处理数据

这些内容是后续数据分析、自动化办公以及 AI 数据处理的重要基础。

---

## 后续优化方向

- 增加用户输入文件路径功能
- 增加异常处理
- 支持不同数量科目的自动计算
- 封装成命令行工具

