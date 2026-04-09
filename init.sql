-- CREATE DEPARTMENTS
CREATE TABLE departments(
id SERIAL PRIMARY KEY,
name TEXT UNIQUE
);

-- CREATE USERS
CREATE TABLE users(
id SERIAL PRIMARY KEY,
employee_id VARCHAR(10),
first_name TEXT,
last_name TEXT,
date_of_birth DATE,
email TEXT UNIQUE,
department_id INTEGER REFERENCES departments(id)
);

-- SEED DATA
INSERT INTO departments(name) VALUES
('Engineering'),
('HR'),
('Finance'),
('Marketing')
ON CONFLICT DO NOTHING;