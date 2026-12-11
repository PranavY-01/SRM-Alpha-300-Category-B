/*  PostgreSQL and DBMS Training | Udemy Course 
----------------------------------------------------------------------------------------------
    Section 29. Materialized Views and Performance Optimization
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

-- B. Materialized Views

CREATE MATERIALIZED VIEW user_post_summary AS
SELECT u.id AS user_id, u.name AS user_name, COUNT(p.id) AS post_count
FROM users u
INNER JOIN posts p ON u.id = p.user_id
GROUP BY u.id, u.name;

SELECT * FROM user_post_summary;

Select COUNT(*) AS comment_count FROM user_post_summary
WHERE user_id = 1;

-- C. Refreshing Materialized Views

REFRESH MATERIALIZED VIEW user_post_summary;

-- D. Performance Optimization

SELECT * FROM posts
LEFT JOIN posts on posts.user_id = users.id
LEFT JOIN comments ON comments.post_id = posts.id;

-- E. Query Optimization

SELECT date_trunc('week', created_at) AS post_date, COUNT(*) AS post_count, COUNT(comments.id) AS comment_count
FROM posts
LEFT JOIN comments ON comments.post_id = posts.id
GROUP BY post_date
ORDER BY post_date;

----------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------