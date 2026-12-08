"""
Exercise: Employee Directory Joins
Module 3 | Lesson 4 | ~35 min

Objective:
  Write INNER JOIN and LEFT JOIN queries across three related tables to
  answer real-world HR questions. Understanding the difference between
  INNER JOIN (only matching rows) and LEFT JOIN (all left rows, NULLs
  for non-matches) is a critical SQL skill.
"""

import sqlite3

# ── Database setup (provided — do not modify) ─────────────────────────────────
conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("PRAGMA foreign_keys = ON")

conn.executescript("""
    CREATE TABLE departments (
        id   INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        city TEXT NOT NULL
    );

    CREATE TABLE employees (
        id            INTEGER PRIMARY KEY,
        name          TEXT NOT NULL,
        email         TEXT,
        salary        REAL,
        department_id INTEGER REFERENCES departments(id)
    );

    CREATE TABLE projects (
        id          INTEGER PRIMARY KEY,
        title       TEXT NOT NULL,
        employee_id INTEGER REFERENCES employees(id)
    );

    INSERT INTO departments VALUES
      (1, 'Engineering', 'San Francisco'),
      (2, 'Marketing',   'New York'),
      (3, 'Design',      'Austin'),
      (4, 'Legal',       'Chicago');   -- no employees assigned yet

    INSERT INTO employees VALUES
      (1, 'Alice Chen',    'alice@co.com',   115000, 1),
      (2, 'Bob Martinez',  'bob@co.com',      85000, 2),
      (3, 'Carol Singh',   'carol@co.com',    98000, 1),
      (4, 'Dan Okafor',    'dan@co.com',      72000, 3),
      (5, 'Elena Petrov',  'elena@co.com',   105000, 1),
      (6, 'Frank Nguyen',  'frank@co.com',    91000, NULL);  -- not in any department

    INSERT INTO projects VALUES
      (1, 'API Redesign',        1),
      (2, 'Brand Campaign',      2),
      (3, 'Cloud Migration',     3),
      (4, 'UI Style Guide',      4),
      (5, 'Security Audit',      1),
      (6, 'Social Media Launch', 2);
    -- Note: employee 5 (Elena) and 6 (Frank) have no projects yet.
""")
conn.commit()


# ── Query 1: INNER JOIN — employees with their department ─────────────────────
# INNER JOIN returns only rows where a match exists in BOTH tables.
# Employees without a department (Frank) will NOT appear.
print("1. All employees with their department and city:")

query1 = """
    SELECT employees.name AS employee_name,
           departments.name AS dept_name,
           departments.city
    FROM employees
    INNER JOIN departments ON employees.department_id = departments.id
    ORDER BY departments.name, employees.name
"""
for row in conn.execute(query1):
    print(f"   {row['employee_name']} — {row['dept_name']} ({row['city']})")

# ── Query 2: LEFT JOIN — all employees, even those without a department ────────
# LEFT JOIN returns ALL rows from the left table (employees), filling in
# NULL for department columns when no match exists.
print("2. All employees (including those not in a department):")

query2 = """
    SELECT employees.name AS employee_name,
           departments.name AS dept_name
    FROM employees
    LEFT JOIN departments ON employees.department_id = departments.id
    ORDER BY employees.name
"""
for row in conn.execute(query2):
    dept = row['dept_name'] or "No department"
    print(f"   {row['employee_name']} — {dept}")


# ── Query 3: INNER JOIN — employees with their projects ───────────────────────
print("3. Employees and their assigned projects:")

query3 = """
    SELECT employees.name AS employee_name,
           projects.title AS project_title
    FROM employees
    INNER JOIN projects ON employees.id = projects.employee_id
    ORDER BY employees.name, projects.title
"""
for row in conn.execute(query3):
    print(f"   {row['employee_name']} → {row['project_title']}")


# ── Query 4: LEFT JOIN — all employees, showing project or "No project" ────────
print("4. All employees and their project (or 'No project assigned'):")

query4 = """
    SELECT employees.name AS employee_name,
           projects.title AS project_title
    FROM employees
    LEFT JOIN projects ON employees.id = projects.employee_id
    ORDER BY employees.name, projects.title
    """
for row in conn.execute(query4):
    project = row['project_title'] or "No project assigned"
    print(f"   {row['employee_name']} → {project}")



# ── Query 5: Three-table JOIN — employees, departments, and projects ───────────
print("5. Full directory: employee, department, project:")

query5 = """
    SELECT employees.name AS employee_name,
           departments.name AS dept_name,
           projects.title AS project_title
    FROM employees
    LEFT JOIN departments ON employees.department_id = departments.id
    LEFT JOIN projects ON employees.id = projects.employee_id
    ORDER BY employees.name, departments.name, projects.title
    """
for row in conn.execute(query5):
    dept    = row['dept_name']    or "—"
    project = row['project_title'] or "—"
    print(f"   {row['employee_name']:<16} | {dept:<15} | {project}")


conn.close()

# OUTPUT:
# 1. All employees with their department and city:
#    Dan Okafor — Design (Austin)
#    Alice Chen — Engineering (San Francisco)
#    Carol Singh — Engineering (San Francisco)
#    Elena Petrov — Engineering (San Francisco)
#    Bob Martinez — Marketing (New York)
# 2. All employees (including those not in a department):
#    Alice Chen — Engineering
#    Bob Martinez — Marketing
#    Carol Singh — Engineering
#    Dan Okafor — Design
#    Elena Petrov — Engineering
#    Frank Nguyen — No department
# 3. Employees and their assigned projects:
#    Alice Chen → API Redesign
#    Alice Chen → Security Audit
#    Bob Martinez → Brand Campaign
#    Bob Martinez → Social Media Launch
#    Carol Singh → Cloud Migration
#    Dan Okafor → UI Style Guide
# 4. All employees and their project (or 'No project assigned'):
#    Alice Chen → API Redesign
#    Alice Chen → Security Audit
#    Bob Martinez → Brand Campaign
#    Bob Martinez → Social Media Launch
#    Carol Singh → Cloud Migration
#    Dan Okafor → UI Style Guide
#    Elena Petrov → No project assigned
#    Frank Nguyen → No project assigned
# 5. Full directory: employee, department, project:
#    Alice Chen       | Engineering     | API Redesign
#    Alice Chen       | Engineering     | Security Audit
#    Bob Martinez     | Marketing       | Brand Campaign
#    Bob Martinez     | Marketing       | Social Media Launch
#    Carol Singh      | Engineering     | Cloud Migration
#    Dan Okafor       | Design          | UI Style Guide
#    Elena Petrov     | Engineering     | —
#    Frank Nguyen     | —               | —