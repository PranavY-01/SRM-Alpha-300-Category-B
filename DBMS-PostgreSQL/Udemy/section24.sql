/*  PostgreSQL and DBMS Training | Udemy Course 
----------------------------------------------------------------------------------------------
    Section 24. Basic Query Techniques - Indexing, EXPLAIN and EXPLAIN ANALYZE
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
    ('Charlie', 'charlie@example.com'),
    ('David', 'david@example.com'),
    ('Eve', 'eve@example.com'),
    ('Frank', 'frank@example.com');

INSERT INTO posts (user_id, title, content)
VALUES
    (1, 'Post by Alice', 'Content of Alice''s post'),
    (2, 'Post by Bob', 'Content of Bob''s post'),
    (1, 'Another post by Alice', 'Content of Alice''s second post'),
    (3, 'Post by Charlie', 'Content of Charlie''s post'),
    (4, 'Post by David', 'Content of David''s post'),
    (5, 'Post by Eve', 'Content of Eve''s post');

INSERT INTO comments (post_id, user_id, content)
VALUES
    (1, 2, 'Comment by Bob on Alice''s post'),
    (1, 3, 'Comment by Charlie on Alice''s post'),
    (2, 1, 'Comment by Alice on Bob''s post'),
    (3, 2, 'Comment by Bob on Alice''s second post'),
    (4, 1, 'Comment by Alice on David''s post'),
    (5, 6, 'Comment by Frank on Eve''s post');

-- B. Indexing

CREATE INDEX idx_posts_user_id ON posts(user_id);
CREATE INDEX idx_comments_post_id ON comments(post_id);

SELECT * FROM posts WHERE user_id = 1;
SELECT * FROM comments WHERE post_id = 1;

-- C. EXPLAIN and EXPLAIN ANALYZE

BEGIN;
    EXPLAIN SELECT * FROM comments WHERE post_id = 1;
    EXPLAIN ANALYZE SELECT * FROM comments WHERE post_id = 1;
COMMIT;

------------------------------------------------------------------------------
------------------------------------------------------------------------------