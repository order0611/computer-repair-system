# Computer Repair System

一個使用 Python 開發的電腦維修管理系統，透過 SQL Server 儲存維修紀錄，提供客戶資料的新增、查詢、修改與刪除功能。

本專案主要用於練習 Python、SQL Server 資料庫整合、例外處理、Logging 與 Git 版本控制。

## 系統功能

- 新增維修紀錄：輸入客戶姓名、電話、電腦型號與故障問題。
- 查詢維修紀錄：依照客戶姓名搜尋維修資料。
- 顯示全部紀錄：列出資料庫內所有維修紀錄。
- 修改維修紀錄：依照客戶編號修改指定欄位。
- 刪除維修紀錄：依照客戶編號刪除資料，並提供刪除確認。
- Logging 紀錄：記錄系統執行資訊與資料庫操作結果。
- 物件模型驗證：使用 `@property` 與 setter 清理前後空白並驗證必填欄位。
- 例外處理：處理資料庫操作錯誤，並在適當時機回滾交易。

## 使用技術

- Python
- 物件導向程式設計
- SQL Server
- pyodbc
- Logging
- GitHub
## 測試成果
- 使用 unittest  撰寫單元測試。
- 完成 40 個測試案例，全部通過。
- calculator.py、customers.py、logs.py 核心程式碼覆蓋率達 100%。
- 整體測試覆蓋率 98%。
- 使用 Mock 模擬資料庫操作，測試成功與失敗情境。
- 實際連接 SQL Server，驗證新增、查詢、修改與刪除功能。

## 專案架構

```text
computer_Repair_system/
│
├── main.py                 # 程式主選單與流程控制
├── customers.py            # 客戶資料 CRUD 功能
├── models.py               # 資料與領域模型（如 CustomerRecord）
├── database.py             # 資料庫連線
├── database_setup.sql      # 資料庫與資料表建立腳本
├── logs.py                 # Logging 設定
├── calculator.py           # 測試用計算與判斷功能
│
├── test_calculator.py      # 計算功能單元測試
├── test_customers.py       # 客戶功能單元測試
├── test_models.py          # 模型類別單元測試
│
├── learning/              
│   └── oop.py              # 物件導向程式設計（OOP）練習
│
├── logs/                   # 程式執行後自動產生
│   └── app.log             # 系統執行紀錄
│
├── .gitignore              # Git 忽略檔案設定
└── readme.md               # 專案說明文件
```

## 環境需求

- Windows 10/11
- Python 3.15.2
- Microsoft SQL Server
- SQL Server Management Studio (SSMS)
- ODBC Driver 18 for SQL Server
- Python 套件：pyodbc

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
### 4. 建立資料庫

使用 SQL Server Management Studio 開啟 `database_setup.sql`，
執行腳本以建立 ComputerRepair 資料庫與 Customers 資料表。

### 5. 執行程式

```bash
python main.py
```
## 資料庫連線設定

本專案使用 pyodbc 連接 Microsoft SQL Server。

連線環境：
- ODBC Driver 18 for SQL Server
- Server：localhost,1433
- Database：ComputerRepair
- 驗證方式：Windows Authentication
- Encrypt：yes
- TrustServerCertificate：yes

請依照自己的 SQL Server 環境修改 database.py 中的連線設定。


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

