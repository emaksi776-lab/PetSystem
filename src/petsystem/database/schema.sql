PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS care_tasks;
DROP TABLE IF EXISTS medical_records;
DROP TABLE IF EXISTS animals;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS roles;

CREATE TABLE roles (
    role_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    login TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role_id INTEGER NOT NULL,
    FOREIGN KEY (role_id) REFERENCES roles(role_id)
        ON DELETE RESTRICT ON UPDATE CASCADE
);

CREATE TABLE animals (
    animal_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    species TEXT NOT NULL,
    breed TEXT,
    birth_date TEXT,
    admission_date TEXT NOT NULL,
    is_healthy INTEGER NOT NULL DEFAULT 1 CHECK(is_healthy IN (0,1)),
    emotional_state TEXT,
    vet_id INTEGER,
    FOREIGN KEY (vet_id) REFERENCES employees(employee_id)
        ON DELETE SET NULL ON UPDATE CASCADE
);

CREATE TABLE medical_records (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    animal_id INTEGER NOT NULL,
    disease_name TEXT NOT NULL,
    symptoms TEXT,
    diagnosis_date TEXT NOT NULL,
    treatment TEXT,
    vet_id INTEGER,
    FOREIGN KEY (animal_id) REFERENCES animals(animal_id)
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (vet_id) REFERENCES employees(employee_id)
        ON DELETE SET NULL ON UPDATE CASCADE
);

CREATE TABLE care_tasks (
    task_id INTEGER PRIMARY KEY AUTOINCREMENT,
    animal_id INTEGER NOT NULL,
    employee_id INTEGER NOT NULL,
    task_type TEXT NOT NULL,
    description TEXT,
    scheduled_time TEXT NOT NULL,
    is_done INTEGER NOT NULL DEFAULT 0 CHECK(is_done IN (0,1)),
    FOREIGN KEY (animal_id) REFERENCES animals(animal_id)
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
        ON DELETE CASCADE ON UPDATE CASCADE
);