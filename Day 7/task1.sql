
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    marks INTEGER
);
INSERT INTO students (id, name, marks)
VALUES (1, 'Arun', 85);
INSERT INTO students (id, name, marks)
VALUES (2, 'Priya', 90);
SELECT * FROM students;
SELECT name, marks FROM students;
UPDATE students
SET marks = 95
WHERE id = 2;
DELETE FROM students
WHERE id = 1;
