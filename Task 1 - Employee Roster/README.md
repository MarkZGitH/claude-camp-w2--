# 练习 1：员工花名册管理器

一个面向澳洲 HR 场景的极简员工花名册管理工具，使用最基础的 Python 语法实现。

## 功能

- ✅ 添加员工（员工 ID 从 EMP001 自动递增，永不复用）
- ✅ 查看员工（支持全部 / 仅在职 / 按 ID 查询三种模式）
- ✅ 按姓名模糊搜索（不区分大小写）
- ✅ 修改员工信息
- ✅ 离职处理（软删除，记录保留以符合 Fair Work 7 年保留要求）
- ✅ 数据持久化到本地 JSON 文件
- ✅ 输入校验与友好错误提示

## 字段设计

| 字段 | 说明 |
|---|---|
| employee_id | 自动生成，格式 EMP001 |
| first_name / surname | 姓与名分开存储（符合澳洲薪资系统 STP 申报标准）|
| gender | Male / Female / Other / Prefer not to say |
| email | 邮箱 |
| employment_type | Full-time / Part-time / Casual |
| start_date | 入职日期 |
| position | 职位 |
| visa_status | Citizen / PR / Work Visa |
| status | Active / Terminated |

## 运行方式

需要 Python 3.6 以上版本。在本文件夹下打开终端，运行：

```bash
python3 employee_roster.py
```

首次运行会在本文件夹生成 `employees.json` 数据文件（已通过仓库根目录的 `.gitignore` 排除，不会上传到 GitHub）。

## 可视化界面

本文件夹还包含一个采用 Apple 官方网站设计语言的 HTML 可视化界面 `employee_roster.html`，使用浏览器 localStorage 存储数据。

**使用方法**：双击文件在浏览器中直接打开即可，无需安装任何依赖。

## 合规说明

- 离职员工记录采用软删除（仅修改 status 字段），符合 Fair Work Regulations 7 年记录保留要求
- 员工 ID 永不复用
- 员工数据文件 `employees.json` 已在仓库的 `.gitignore` 中排除，避免个人信息上传到公开仓库

## 文件清单

| 文件 | 说明 |
|---|---|
| `employee_roster.py` | Python 命令行版本 |
| `employee_roster.html` | HTML 可视化界面（Apple 设计风格）|
| `README.md` | 本说明文件 |