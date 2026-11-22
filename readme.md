# Computer Repair System

一個使用 Python 開發的電腦維修管理系統，透過 SQL Server 儲存維修紀錄，提供客戶資料的新增、查詢、修改與刪除功能。

本專案主要用於練習 Python、SQL Server 資料庫整合、例外處理、Logging 與 Git 版本控制。

# 系統功能

- 新增維修紀錄：輸入客戶姓名、電話、電腦型號與故障問題。
- 查詢維修紀錄：依照客戶姓名搜尋維修資料。
- 顯示全部紀錄：列出資料庫內所有維修紀錄。
- 修改維修紀錄：依照客戶編號修改指定欄位。
- 刪除維修紀錄：依照客戶編號刪除資料，並提供刪除確認。
- Logging 紀錄：記錄系統執行資訊與資料庫操作結果。
- 例外處理：處理資料庫操作錯誤，並在適當時機回滾交易。

# 使用技術

- Python
- SQL Server
- pyodbc
- Logging
- Github

## 環境需求

-Windows10/11
-Python3.15.2
- Microsoft SQL Server
- SQL Server Management Studio (SSMS)
- ODBC Driver 18 for SQL Server
- Python 套件：pyodbc

# 執行方式


## 安裝與執行方式

### 1. 下載專案

```bash
git clone https://github.com/order0611/computer-repair-system.git
```

進入專案資料夾：

```bash
cd computer-repair-system
```

### 2. 建立 Python 虛擬環境

```bash
python -m venv .venv
```

啟用虛擬環境：

```powershell
.venv\Scripts\activate
```

### 3. 安裝必要套件

```bash
pip install pyodbc
```

### 4. 執行程式

```bash
python main.py
```


## 資料庫結構

本專案使用 SQL Server 儲存維修紀錄。

- 資料庫名稱：`ComputerRepair`
- 資料表名稱：`Customers`

| 欄位名稱 | 資料型態 | NULL | 說明 |
|---|---|---|---|
| CustomerID | int IDENTITY | NOT NULL | 主鍵，自動遞增 |
| CustomerName | nvarchar(50) | NOT NULL | 客戶姓名 |
| Phone | varchar(30) | NULL | 客戶電話 |
| ComputerModel | nvarchar(100) | NOT NULL | 電腦型號 |
| Problem | nvarchar(500) | NOT NULL | 故障問題 |
| CreatedAt | datetime2(3) | NULL | 建立時間，預設值為 SYSDATETIME() |

