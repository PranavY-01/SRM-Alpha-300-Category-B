/*  PostgreSQL and DBMS Training | Udemy Course 
----------------------------------------------------------------------------------------------
    Section 28. Merging Tables and Views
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

CREATE TABLE tags (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    post_id INT REFERENCES posts(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL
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

INSERT INTO tags (user_id, post_id, name)
VALUES
    (1, 1, 'Tag1'),
    (2, 2, 'Tag2'),
    (1, 3, 'Tag3'),
    (3, 4, 'Tag4');

-- B. Merging Tables and Views

WITH tagged_posts AS (
    SELECT posts.id AS post_id, posts.title AS post_title, tags.name AS tag_name
    FROM posts
    LEFT JOIN tags ON posts.id = tags.post_id
)

SELECT users.name AS user_name, tagged_posts.post_title, tagged_posts.tag_name
FROM users
JOIN posts ON users.id = posts.user_id
LEFT JOIN tagged_posts ON posts.id = tagged_posts.post_id
GROUP BY users.name, tagged_posts.post_title, tagged_posts.tag_name
ORDER BY COUNT(tagged_posts.tag_name) DESC;

WITH user_posts AS (
    SELECT users.id AS user_id, users.name AS user_name, posts.id AS post_id, posts.title AS post_title
    FROM users
    LEFT JOIN posts ON users.id = posts.user_id
)

SELECT * FROM user_posts;

-- C. Replacing Views

REPLACE VIEW user_posts_view AS
SELECT users.id AS user_id, users.name AS user_name, posts.id AS post_id, posts.title AS post_title
FROM users
LEFT JOIN posts ON users.id = posts.user_id
ORDER BY users.name,
LIMIT 10;

----------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------