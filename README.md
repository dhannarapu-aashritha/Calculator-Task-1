# 🚀 Premium CLI Calculator & DBMS Internship Portfolio

Welcome to the **Task 1: Calculator CLI App** repository, completed as part of the **Python Developer Internship**.

This project contains a highly robust, interactive, and beautifully styled command-line calculator built with Python, along with a comprehensive database design section and detailed explanations of core relational database (DBMS) concepts.

---

## 📂 Project Structure

- **[calculator.py](file:///c:/Users/JNVS_HOME/OneDrive/Desktop/shashank%20reddy%20cse/Aurora%20University/2nd%20year/Term%204%202nd/Perservex%20Internship/Aashritha/task%201%20Calculator/calculator.py)**: The main Python CLI application.
- **[README.md](file:///c:/Users/JNVS_HOME/OneDrive/Desktop/shashank%20reddy%20cse/Aurora%20University/2nd%20year/Term%204%202nd/Perservex%20Internship/Aashritha/task%201%20Calculator/README.md)**: Project documentation, session database schema design, and 10 DBMS interview answers.

---

## 🛠️ Task 1: Calculator CLI App

A premium, user-friendly CLI calculator written in Python featuring robust error protection, session history, and rich terminal output styling.

### Key Features
1. **Interactive Loop**: Stays active, prompting the user for operations until they choose to exit.
2. **Modular Architecture**: Uses isolated Python functions for every mathematical calculation.
3. **Advanced Operations**: Supports basic math (`+`, `-`, `*`, `/`) alongside power/exponentiation (`^`), modulo (`%`), and square root (`√`).
4. **Input Validation & Safety**: Gracefully handles division-by-zero, negative square roots, and alphabetical inputs without crashing.
5. **Session History Memory**: Keeps track of all operations executed during the session, viewable at any time.
6. **Cross-Platform Beautiful Design**: Uses ANSI color escape codes for rich colors (green, yellow, red, cyan) and robust text box borders. Automatically enables virtual terminal processing for modern Windows consoles.

### How to Run

Ensure you have Python 3.x installed. Run the script using your terminal:

```bash
python calculator.py
```

### Demonstration Interface Preview
```text
==================================================
        🚀 PREMIUM COMMAND-LINE CALCULATOR 🚀
==================================================

Select an operation:
  1. Add (+)
  2. Subtract (-)
  3. Multiply (*)
  4. Divide (/)
  5. Power (^)
  6. Modulo (%)
  7. Square Root (√)
  8. View History
  9. Exit
--------------------------------------------------
Enter choice (1-9):
```

---

## 📊 Outcome: Well-Structured Database Schema

To address the **"Outcome: A well-structured schema"** requirement, we have designed a fully-normalized database schema to store **Calculator Session History**. This schema showcases modern relational database design principles, including proper constraints, keys, and relational cardinality.

### 1. ER Diagram (Entity-Relationship)

```mermaid
erDiagram
    SESSIONS ||--o{ CALCULATIONS : "has"
    
    SESSIONS {
        int session_id PK
        timestamp start_time
        timestamp end_time
    }
    
    CALCULATIONS {
        int calculation_id PK
        int session_id FK
        decimal num_1
        decimal num_2
        string operator
        decimal result
        timestamp created_at
    }
```

### 2. Schema SQL DDL (Data Definition Language)

Below is the production-ready SQL script to initialize this structure in a relational database (e.g., MySQL or PostgreSQL):

```sql
-- Create Sessions table to group calculations by runtime session
CREATE TABLE sessions (
    session_id INT AUTO_INCREMENT PRIMARY KEY,
    start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    end_time TIMESTAMP NULL
) ENGINE=InnoDB;

-- Create Calculations table with proper relational constraints
CREATE TABLE calculations (
    calculation_id INT AUTO_INCREMENT PRIMARY KEY,
    session_id INT NOT NULL,
    num_1 DECIMAL(18, 4) NOT NULL,
    num_2 DECIMAL(18, 4) DEFAULT NULL, -- Nullable for unary operations like Square Root
    operator VARCHAR(5) NOT NULL,
    result DECIMAL(18, 4) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Enforce referential integrity using Foreign Key
    CONSTRAINT fk_calculation_session
        FOREIGN KEY (session_id) 
        REFERENCES sessions(session_id)
        ON DELETE CASCADE
) ENGINE=InnoDB;
```

---

## 📝 DBMS / SQL Interview Questions & Answers

### 1. What is normalization?
**Normalization** is a systematic database design technique used to organize tables in a relational database. Its main goals are to **minimize data redundancy** (duplication) and **eliminate data anomalies** (insertion, update, and deletion issues). 

The process involves dividing large, bloated tables into smaller, cohesive tables and establishing logical relationships between them using primary and foreign keys. Normalization follows sequential rules called **Normal Forms (NF)**:
*   **1NF (First Normal Form)**: A table is in 1NF if all columns contain atomic (indivisible) values and there are no repeating groups of columns.
*   **2NF (Second Normal Form)**: The table must be in 1NF, and all non-key columns must be **fully functionally dependent** on the entire primary key (no partial dependencies on a subset of a composite primary key).
*   **3NF (Third Normal Form)**: The table must be in 2NF, and there must be no **transitive functional dependencies** (non-key columns must depend *only* on the primary key, not on other non-key columns).

---

### 2. Explain Primary Key vs. Foreign Key.

Relational databases rely heavily on keys to define rows and link tables together.

| Feature | Primary Key (PK) | Foreign Key (FK) |
| :--- | :--- | :--- |
| **Purpose** | Uniquely identifies a specific record in a table. | Links a table to another table by referencing a PK. |
| **Uniqueness** | Must be strictly unique for every row. | Can contain duplicate values (representing 1-to-Many relationships). |
| **Nullability** | Cannot contain `NULL` values. | Can contain `NULL` values (signifying optional relationships). |
| **Count Limit** | Exactly **one** Primary Key allowed per table. | A table can have **multiple** Foreign Keys. |
| **Example** | `session_id` in the `sessions` table. | `session_id` in the `calculations` table referencing `sessions`. |

---

### 3. What are constraints?
**Constraints** are declarative rules enforced on columns or tables in a database to ensure the **accuracy, reliability, and integrity** of the stored data. If a user or program attempts to perform an operation that violates a constraint, the database engine rejects the transaction.

Key database constraints include:
1.  `NOT NULL`: Guarantees that a column cannot store a `NULL` (empty) value.
2.  `UNIQUE`: Ensures that all values in a column are distinct from one another.
3.  `PRIMARY KEY`: A combination of `NOT NULL` and `UNIQUE`. Uniquely identifies each row.
4.  `FOREIGN KEY`: Enforces referential integrity between two tables.
5.  `CHECK`: Validates that all values in a column satisfy a specific boolean expression (e.g., `CHECK (age >= 18)`).
6.  `DEFAULT`: Provides a default fallback value if none is specified during insertion (e.g., `DEFAULT CURRENT_TIMESTAMP`).

---

### 4. What is a surrogate key?
A **surrogate key** is an artificial, system-generated unique identifier assigned to a table row. It has **no business meaning** or semantic connection to the real-world properties of the entity.
*   **Characteristics**: Typically sequential integers (using `AUTO_INCREMENT`, `IDENTITY`, or `SERIAL`) or globally unique values like `UUID`.
*   **Contrast**: A **Natural Key** is a unique identifier made of columns that already exist in the real world and have a semantic business meaning (e.g., Social Security Number, Email Address, or Vehicle Identification Number).
*   **Advantage**: If natural key values change (e.g., a user changes their email address), database relationships can break or require complex cascading updates. Surrogate keys never change, making database indexing and joins highly stable and fast.

---

### 5. How do you avoid data redundancy?
Data redundancy occurs when the same piece of information is stored in multiple places within a database, wasting storage and risking data inconsistency. We avoid data redundancy through:
1.  **Strict Database Normalization**: Breaking down composite information into distinct, single-purpose tables (e.g., storing customer addresses in one table and linking to them, rather than repeating the address string on every single order row).
2.  **Proper Foreign Key Relationships**: Referencing a record in a parent table via its small primary key rather than replicating its entire row data.
3.  **Avoiding Derived Columns**: Do not hardcode columns that can be calculated on-the-fly (e.g., instead of storing a `total_amount` column that might become out of sync, calculate it by summing product prices at runtime).
4.  **Applying Constraints**: Utilizing `UNIQUE` and `PRIMARY KEY` constraints to prevent duplicate entries from being created.

---

### 6. What is an ER diagram?
An **Entity-Relationship (ER) Diagram** is a visual flowchart that represents the structural blueprint of a database. It maps out how "entities" (objects, concepts, or things, such as `Students` or `Sessions`) relate to one another within a database system.

ER Diagrams consist of three fundamental components:
*   **Entities (Rectangles)**: The tables or objects (e.g., `User`).
*   **Attributes (Ovals)**: The columns or properties belonging to an entity (e.g., `email`, `first_name`).
*   **Relationships (Diamonds/Lines)**: How the entities interact or connect (e.g., a `User` *makes* a `Calculation`). Cardinality notations (like crow's foot notation) indicate if relationships are one-to-one, one-to-many, or many-to-many.

---

### 7. What are the types of relationships in DBMS?
Relational databases model connections between tables using three main types of relationships:

1.  **One-to-One (1:1)**:
    *   A row in Table A can connect to at most one row in Table B, and vice-versa.
    *   *Example*: A `User` table and a `UserProfile` table. Each user has exactly one profile.
2.  **One-to-Many (1:N) or Many-to-One (N:1)**:
    *   A row in Table A can be associated with multiple rows in Table B, but a row in Table B relates to only one row in Table A.
    *   *Example*: One `Session` can contain many individual `Calculations`, but each calculation belongs to exactly one session.
3.  **Many-to-Many (M:N)**:
    *   Multiple rows in Table A can relate to multiple rows in Table B.
    *   *Example*: `Students` and `Courses`. A student can take multiple courses, and a course can be taken by multiple students.
    *   *Resolution*: Relational databases do not support direct M:N links. Instead, a **Junction/Associative Table** containing foreign keys referencing both tables is used to split the M:N relationship into two 1:N relationships.

---

### 8. Explain the purpose of AUTO_INCREMENT.
The purpose of `AUTO_INCREMENT` is to automatically generate a unique, sequential numerical value for a new row whenever it is inserted into a table. 
*   **How it works**: By default, it starts at `1` and increments by `1` with every new row.
*   **Primary Benefit**: It frees developers from manually finding the maximum existing key value and calculating the next one when inserting records. This prevents **race conditions** (where two concurrent users try to insert a record with the same generated ID at the exact same millisecond) and guarantees a perfect, continuous list of unique primary keys.

---

### 9. What is the default storage engine in MySQL?
The default storage engine in MySQL (since version 5.5.5) is **InnoDB**. 

Prior to version 5.5, **MyISAM** was the default. InnoDB is vastly superior for modern enterprise applications due to several key factors:
*   **ACID Transactions**: InnoDB supports transactions with full Commit, Rollback, and crash-recovery capabilities, ensuring database operations are highly safe.
*   **Foreign Key Constraints**: It fully supports referential integrity checks (MyISAM does not enforce foreign keys).
*   **Row-Level Locking**: When modifying a row, InnoDB only locks that specific row. MyISAM locks the entire table, leading to poor concurrency and slow performance during high volumes of simultaneous writes.

---

### 10. What is a composite key?
A **composite key** (or composite primary key) is a primary key that is composed of **two or more columns** that, when combined, uniquely identify a row in a table.
*   **Use Case**: Highly common in **Junction/Associative Tables** used to map many-to-many relationships.
*   **Example**: Imagine an enrollment table mapping `Students` to `Courses`.
    *   `student_id` is not unique on its own (a student can take multiple courses).
    *   `course_id` is not unique on its own (a course can have multiple students).
    *   The combination `(student_id, course_id)` is strictly unique and forms a composite primary key, preventing a student from enrolling in the same course twice.
