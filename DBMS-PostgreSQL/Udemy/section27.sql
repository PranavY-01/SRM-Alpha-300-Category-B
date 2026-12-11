/*  PostgreSQL and DBMS Training | Udemy Course 
----------------------------------------------------------------------------------------------
    Section 27. Recursive Common Table Expressions
----------------------------------------------------------------------------------------------
*/ 

-- A. Adding Data

CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    parent_id INT REFERENCES categories(id) ON DELETE CASCADE
);

INSERT INTO categories (name, parent_id)
VALUES
    ('Electronics', NULL),
    ('Computers', 1),
    ('Laptops', 2),
    ('Desktops', 2),
    ('Smartphones', 1),
    ('Cameras', 1),
    ('DSLR', 6),
    ('Mirrorless', 6);  

-- B. Recursive Common Table Expressions (CTEs)

WITH RECURSIVE category_hierarchy AS (
    SELECT id, name, parent_id
    FROM categories
    WHERE parent_id IS NULL
    UNION ALL
    SELECT c.id, c.name, c.parent_id
    FROM categories c
    INNER JOIN category_hierarchy ch ON c.parent_id = ch.id
)

SELECT * FROM category_hierarchy;

----------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------