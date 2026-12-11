/*  PostgreSQL and DBMS Training | Udemy Course 
----------------------------------------------------------------------------------------------
    Section 30. Handling Concurrency and Reversibility in Transactions
----------------------------------------------------------------------------------------------
*/ 

-- A. Creating Tables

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

INSERT INTO accounts (user_id, balance) VALUES
(1, 1000.00),
(2, 500.00),
(3, 750.00);

INSERT INTO transactions (account_id, amount, transaction_type) VALUES
(1, 100.00, 'credit'),
(1, 50.00, 'debit'),
(2, 200.00, 'credit'),
(3, 150.00, 'debit');

SELECT * FROM accounts;
SELECT * FROM transactions;

-- B. Handling Concurrency

UPDATE accounts 
SET balance = balance - 50.00 
WHERE id = 1; -- Alice's account

SELECT * FROM accounts;

-- C. Transaction Management and Clean-up

BEGIN;
    UPDATE accounts 
    SET balance = balance - 100.00
    WHERE id = 2; -- Bob's account
COMMIT;
ROLLBACK;

SELECT * FROM accounts;

----------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------