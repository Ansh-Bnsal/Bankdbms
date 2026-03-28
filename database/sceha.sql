-- Create Database
CREATE DATABASE BansalBank;
GO

USE BansalBank;

-- Users Table
CREATE TABLE Users (
    user_id INT IDENTITY PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    password VARCHAR(100),
    role VARCHAR(20),
    created_at DATETIME DEFAULT GETDATE()
);

-- Accounts Table
CREATE TABLE Accounts (
    Acc_No INT PRIMARY KEY,
    Amount FLOAT
);

-- Transactions Table
CREATE TABLE Transactions (
    Id INT IDENTITY PRIMARY KEY,
    Acc_No INT,
    Type VARCHAR(20),
    Amount FLOAT,
    Date DATETIME DEFAULT GETDATE()
);

-- Sample Data
INSERT INTO Users VALUES ('Ansh Bansal','ansh@gmail.com','1234','customer',GETDATE());
INSERT INTO Users VALUES ('Bank Admin','admin@bank.com','admin123','admin',GETDATE());
INSERT INTO Users VALUES ('Staff One','staff@bank.com','staff123','staff',GETDATE());

INSERT INTO Accounts VALUES (101,5000);
INSERT INTO Accounts VALUES (102,8000);