IF DB_ID(N'ComputerRepair') IS NULL
BEGIN
    CREATE DATABASE ComputerRepair;
END;
GO

USE ComputerRepair;
GO

IF OBJECT_ID(N'dbo.Customers', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.Customers (
        CustomerID INT IDENTITY(1,1) PRIMARY KEY,
        CustomerName NVARCHAR(50) NOT NULL,
        Phone VARCHAR(30) NULL,
        ComputerModel NVARCHAR(100) NOT NULL,
        Problem NVARCHAR(500) NOT NULL,
        CreatedAt DATETIME2(3) NULL
            DEFAULT (SYSDATETIME())
    );
END;
GO