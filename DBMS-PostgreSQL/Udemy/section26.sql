/*  PostgreSQL and DBMS Training | Udemy Course 
----------------------------------------------------------------------------------------------
    Section 26. Simple Common Table Expressions
----------------------------------------------------------------------------------------------
*/ 

-- A. Adding Data

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE posts (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE comments (
    id SERIAL PRIMARY KEY,
    post_id INT REFERENCES posts(id) ON DELETE CASCADE,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO users (name, email)
VALUES
    ('Alice', 'alice@example.com'),
    ('Bob', 'bob@example.com'),
    ('Charlie', 'charlie@example.com');     

INSERT INTO posts (user_id, title, content)
VALUES
    (1, 'Post by Alice', 'Content of Alice''s post'),
    (2, 'Post by Bob', 'Content of Bob''s post'),
    (1, 'Another post by Alice', 'Content of Alice''s second post'),
    (3, 'Post by Charlie', 'Content of Charlie''s post');

INSERT INTO comments (post_id, user_id, content)
VALUES
    (1, 2, 'Comment by Bob on Alice''s post'),
    (1, 3, 'Comment by Charlie on Alice''s post'),
    (2, 1, 'Comment by Alice on Bob''s post'),
    (3, 2, 'Comment by Bob on Alice''s second post'),
    (4, 1, 'Comment by Alice on David''s post');    

-- B. Simple Common Table Expressions (CTEs)

SELECT * FROM users
JOIN posts ON users.id = posts.user_id
WHERE users.name = 'Alice';

WITH alice_posts AS (
    SELECT * FROM posts
    WHERE user_id = (SELECT id FROM users WHERE name = 'Alice')
)

SELECT * FROM alice_posts
JOIN comments ON alice_posts.id = comments.post_id;

----------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------