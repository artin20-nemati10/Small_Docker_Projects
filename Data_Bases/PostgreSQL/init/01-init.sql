
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INTEGER
);

INSERT INTO students (name, age)
VALUES
    ('Artin', 17),
    ('Alex', 18),
    ('John', 19);

CREATE TABLE technologies (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

INSERT INTO technologies (name)
VALUES
    ('Docker'),
    ('Kubernetes'),
    ('Linux'),
    ('PostgreSQL');

