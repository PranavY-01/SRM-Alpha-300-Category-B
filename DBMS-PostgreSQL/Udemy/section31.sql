/*  PostgreSQL and DBMS Training | Udemy Course 
----------------------------------------------------------------------------------------------
    Section 31. Schema Migrations
----------------------------------------------------------------------------------------------
*/ 

-- Lesson 1: Changes to the DB structure and changes to clients need to be made at precisely the same time
-- Lesson 2: When working with other engineers, we need a really easy way to tie the structure of our database to our code

-- A. Creating Tables

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE accounts (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    balance DECIMAL(10, 2) NOT NULL DEFAULT 0.00
);

CREATE TABLE transactions (
    id SERIAL PRIMARY KEY,
    account_id INT REFERENCES accounts(id) ON DELETE CASCADE,
    amount DECIMAL(10, 2) NOT NULL,
    transaction_type VARCHAR(10) CHECK (transaction_type IN ('credit', 'debit')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO users (name, email) 
VALUES
    ('Alice', 'alice@example.com'),
    ('Bob', 'bob@example.com'),
    ('Charlie', 'charlie@example.com');

INSERT INTO accounts (user_id, balance) 
VALUES
    (1, 1000.00),
    (2, 500.00),
    (3, 750.00);

INSERT INTO transactions (account_id, amount, transaction_type) 
VALUES
    (1, 100.00, 'credit'),
    (1, 50.00, 'debit'),
    (2, 200.00, 'credit'),
    (3, 150.00, 'debit'),
    (2, 75.00, 'debit'),
    (3, 300.00, 'credit');

-- B. Migration Files

-- 1. Migration UP

ALTER TABLE users ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP;
ALTER TABLE accounts RENAME COLUMN balance TO account_balance;

-- 2. Migration DOWN

ALTER TABLE users DROP COLUMN created_at;
ALTER TABLE accounts RENAME COLUMN account_balance TO balance;

-- C. Rollback and Forward

BEGIN;
    ALTER TABLE users ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP;
    ALTER TABLE accounts RENAME COLUMN balance TO account_balance;
COMMIT;

SAVEPOINT before_rollback;
SELECT * FROM users;

ROLLBACK TO SAVEPOINT before_rollback;
SELECT * FROM users;

----------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------
