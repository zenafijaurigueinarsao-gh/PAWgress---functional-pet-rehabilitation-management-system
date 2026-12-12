# PAWgress — Functional Pet Rehabilitation Management System

> A local desktop application that helps pet owners organize rehabilitation information, monitor recorded therapy activities, and maintain personal care records for their pets.

## 1. Project Information

| Item | Details |
| --- | --- |
| Project title | PAWgress — Functional Pet Rehabilitation Management System |
| Student name(s) | [Enter full names] |
| Course | CS 26 — Software Development Fundamentals |
| Section | [Enter section] |
| Assessment | Exam 3 (Weeks 6–7): Technical Documentation |
| Submission date | [Enter submission date] |
| Programming language | Python 3 (exact installed version to be confirmed) |
| GUI framework | Tkinter and ttk (current implementation) |
| Database | SQLite 3, through Python's `sqlite3` module |
| Repository | [PAWgress on GitHub](https://github.com/zenafijaurigueinarsao-gh/PAWgress---functional-pet-rehabilitation-management-system) |

**Implementation note:** The current source uses Tkinter, not PyQt. The examination requires PyQt; consequently, this version does not yet fully satisfy the GUI framework requirement. This document describes the existing implementation rather than presenting an unimplemented PyQt interface as complete.

## 2. System Overview and Objectives

### 2.1 Problem Statement

Pet owners caring for animals undergoing rehabilitation may need to keep track of therapy activities, appointments, and changes in their pets' daily condition. When this information is spread across separate notes and records, it can be difficult to review consistently. PAWgress provides a centralized desktop interface for accessing and organizing this information.

### 2.2 Target Users and Purpose

The primary users are pet owners and caregivers of cats and dogs undergoing rehabilitation. The application is designed for the owner's perspective, not as a veterinary administration or clinical diagnosis system. It allows owners to manage pet profiles, record personal care notes, and review available rehabilitation information. It does not prescribe therapy or replace advice from a veterinarian.

### 2.3 Objectives

1. Provide local account registration and sign-in for pet owners.
2. Allow owners to add, view, edit, select, and remove pet profiles.
3. Display recorded therapy activities and track their completion.
4. Present available wellness records, appointments, and personal care notes in an organized interface.
5. Persist account and pet information through SQLite and organize application logic into reusable modules.

### 2.4 Input–Process–Output Model

| Input | Process | Output |
| --- | --- | --- |
| Owner name, email, password | Validate credentials, hash password, store or retrieve account | Account confirmation or sign-in feedback |
| Pet name, species, breed, age, condition | Validate fields and add or update the selected pet record | Updated pet profile and dashboard |
| Recorded therapy activities and completion action | Toggle completion status and compute completion percentage | Updated activity status and progress indicator |
| Existing wellness records and appointments | Sort, summarize, and display stored records | Wellness history, energy chart, schedule, reminders |
| Personal care note | Validate text and attach date and owner name | Saved note available for later viewing |

## 3. Functional Requirements and Workflow

### 3.1 Functional Requirements

| ID | Requirement | Current implementation |
| --- | --- | --- |
| FR-01 | Register and authenticate pet owners | Implemented in authentication module |
| FR-02 | Manage multiple cat and dog profiles | Implemented; add, edit, select, remove |
| FR-03 | Display therapy plan and mark existing activities complete or incomplete | Implemented for existing records |
| FR-04 | Display wellness and therapy completion information | Implemented for existing records |
| FR-05 | View recorded appointments | Implemented; no owner-side booking or rescheduling |
| FR-06 | Add and view personal care notes | Implemented; no note-editing or note-deletion control identified |
| FR-07 | Display pending therapy and upcoming appointment reminders | Implemented as in-app dialog |
| FR-08 | Edit owner name and log out | Implemented |
| FR-09 | Preserve information between application sessions | Implemented using SQLite |
| FR-10 | Create therapy plans, enter wellness history, or create appointments | Not implemented in the inspected owner-facing screens |

Here, **implemented** means that the corresponding logic is present in the inspected source. Full desktop interaction still requires local GUI verification.

### 3.2 General Application Workflow

```mermaid
flowchart TD
    A[Launch PAWgress] --> B[Register or sign in]
    B --> C{Credentials valid?}
    C -- No --> D[Display validation message]
    D --> B
    C -- Yes --> E[Home dashboard]
    E --> F{Pet profile exists?}
    F -- No --> G[Add pet]
    G --> H[Validate and save to SQLite]
    H --> E
    F -- Yes --> I[Select a feature]
    I --> J[View records or perform supported action]
    J --> K[Save changes when applicable]
    K --> E
```

## 4. Object-Oriented Program Design

### 4.1 Architecture and Project Structure

PAWgress separates its main application controller, persistence logic, common interface components, and feature-specific functions. The following tree lists the inspected or directly imported source files; it does not include IDE metadata, caches, or generated database files.

```text
PAWgress---functional-pet-rehabilitation-management-system/
├── main.py                      # Original IDE sample script, not the app launcher
├── README.md
└── PAWgress_Modular/
    ├── main.py                  # Actual application entry point
    ├── database/
    │   └── database.py          # SQLite persistence class
    └── features/
        ├── common.py            # Shared forms, cards, buttons and validation
        ├── theme.py             # Shared color constants
        ├── accounts/view.py     # Owner profile and pet management links
        ├── appointments/view.py # Appointment display
        ├── authentication/view.py # Registration, sign-in and logout
        ├── dashboard/view.py    # Navigation and page rendering
        ├── home/view.py         # Active pet overview
        ├── notifications/view.py # In-app reminders
        ├── pets/view.py         # Pet profile operations
        ├── progress/view.py     # Wellness history and completion display
        ├── records/view.py      # Personal care notes
        └── therapy/view.py      # Therapy completion tracking
```

### 4.2 Class Diagram and Relationships

```mermaid
classDiagram
    class App {
        +db
        +accounts
        +data
        +page
        +root
        +save(target)
        +show(name)
        +auth(create)
        +edit_pet(existing)
        +pet()
    }
    class Database {
        +path
        +load()
        +save(accounts)
        -_write(db, accounts)
    }
    App --> Database : uses injected or default instance
    App --> "many" AccountRecord : stores dictionaries
    class AccountRecord {
        salt
        password
        data
    }
    AccountRecord --> "many" PetRecord : contains pet list
    class PetRecord {
        name
        species
        breed
        age
        age_months
        condition
        tasks
        logs
        appointments
        notes
    }
```

`AccountRecord` and `PetRecord` in this conceptual diagram represent dictionary structures, **not actual Python classes**. The two explicitly defined application classes in the inspected source are `App` and `Database`.

| Class | Responsibility | Key attributes | Key methods |
| --- | --- | --- | --- |
| `App` | Coordinate account state, desktop widgets, navigation and application actions | `db`, `accounts`, `data`, `page`, `root`, `body`, `canvas`, `nav` | `__init__()`, `save()`, `show()`, `auth()`, `logout()`, `edit_pet()`, `select()`, `remove()`, `render_home()` |
| `Database` | Initialize SQLite, serialize account data, retrieve and persist records | `path` | `__init__()`, `_write()`, `load()`, `save()` |

The feature functions are imported into the `App` class namespace and operate as instance methods when called through the application object. They are not separate subclasses. Functions such as `required()` and `age_parts()` remain module-level helpers.

### 4.3 Objects and Constructors

`App()` creates the application object. Its constructor accepts an optional database object, loads stored accounts, establishes the current page and owner data, creates the Tkinter root window, prepares the dashboard, and opens authentication. The actual entry point is inside `PAWgress_Modular/main.py`:

```python
if __name__ == "__main__": App().root.mainloop()
```

The `Database` constructor accepts an optional SQLite path and legacy JSON path. This allows testing with a temporary database instead of modifying the user's real records.

### 4.4 Encapsulation, Inheritance and Polymorphism

| OOP principle | Application evidence and explanation |
| --- | --- |
| Encapsulation | `Database` groups persistence operations. Its internal `_write()` helper is accessed through public `save()` or initialization logic. The underscore is a Python naming convention, not enforced privacy. `App` groups application state and operations, but its dictionaries remain directly accessible. |
| Inheritance | No custom application subclass or explicit inheritance hierarchy was identified in the inspected source. The application instantiates Tkinter widgets rather than subclassing them. A future improvement could introduce a shared base view and specialized page subclasses. |
| Polymorphism | No custom overriding hierarchy was identified. The optional database argument provides a dependency-injection point: another compatible object exposing `load()` and `save()` could be supplied. The dashboard also selects different rendering callbacks through a common argument pattern. These are examples of interface-based flexibility, not evidence of a completed custom inheritance hierarchy. |
| Composition | `App` holds a database object and GUI widgets, while its feature methods cooperate through shared application state. This is the primary structural relationship. |

### 4.5 Class Collaboration: Saving a Pet

The pet feature receives user input and validates it. It then changes the pet list contained in the current account data. `App.save()` forwards the account dictionary to `Database.save()`, which serializes it and writes it to SQLite. The controller subsequently requests the appropriate screen, so the latest information can be presented.

## 5. SQLite Database Design

### 5.1 Database File and Schema

The default database is `PAWgress_Modular/database/pawgress.db`. The constructor creates its table when needed. The current implementation uses one account table and stores the remaining account details as serialized JSON rather than separate relational pet, activity, and appointment tables.

Actual schema from `database/database.py`:

```sql
CREATE TABLE IF NOT EXISTS accounts (
    email TEXT PRIMARY KEY,
    record TEXT NOT NULL
);
```

| Table | Column | Type | Constraint / purpose |
| --- | --- | --- | --- |
| `accounts` | `email` | TEXT | Primary key and account lookup identifier |
| `accounts` | `record` | TEXT | NOT NULL; JSON-serialized account and pet information |

There are no declared foreign keys or separate relational entity tables. The application maintains the logical owner–pet relationship inside the JSON payload.

### 5.2 Logical Data Structure

```text
accounts
  email (primary key)
  record (JSON text)
    ├── salt
    ├── password (derived hash, not plaintext)
    └── data
        ├── owner
        ├── email
        ├── active (selected pet list index)
        └── pets[]
            ├── name, species, breed
            ├── age, age_months, condition
            ├── tasks[]
            ├── logs{}
            ├── appointments[]
            ├── notes[]
            ├── medication
            └── med_days[]
```

The nested structure allows an owner to have multiple pets. Each pet may have multiple activities, appointments and notes. The medication fields are initialized in the pet record, but a medication management screen was not identified. Wellness logs are stored by date. These structures are logical relationships, not SQLite-enforced foreign-key relationships.

### 5.3 CRUD Operations

| Operation | Implemented behavior | Database operation |
| --- | --- | --- |
| Create | Registration creates an account; adding a pet appends a nested record | Insert or replace serialized account |
| Retrieve | Startup loads accounts; sign-in and views access loaded records | Select email and record |
| Update | Owner name, pet information and therapy completion can change | Replace account JSON for its email key |
| Delete | Pet removal deletes a nested item after confirmation | Replace account JSON without the removed pet |

Actual SQL statements used by the persistence class:

```sql
INSERT OR REPLACE INTO accounts VALUES (?, ?);
SELECT email, record FROM accounts;
```

The placeholders bind the account identifier and serialized record instead of constructing SQL from user input. `INSERT OR REPLACE` handles insertion and replacement at account level. Pet removal is a logical deletion within the JSON payload; **there is no SQL `DELETE` statement or account-deletion operation in the current persistence class**.

### 5.4 Connection Management, Transactions and Errors

The database methods use a `sqlite3.connect()` context manager. When a transaction exits normally, the context manager commits it; on an exception, it rolls it back. There are no explicit `commit()` or `rollback()` calls in the inspected class. The context manager handles transactions but does not explicitly close the connection; explicit connection closure would make resource management clearer.

During registration, a failed write removes the newly created in-memory account and presents an error. For ordinary application saves, the controller catches `OSError` and `sqlite3.Error` and warns that changes remain in memory only. The current flow can still render the requested page after a failed save, so a refreshed view is not sufficient evidence that a record was persisted.

The constructor also supports importing a legacy `pawgress_accounts.json` file from the user's home directory when the SQLite table is empty. This is a migration mechanism, not a live synchronization service.

### 5.5 Authentication and Data Protection

Passwords are processed with PBKDF2-HMAC-SHA256 using a randomly generated salt and 600,000 iterations. Sign-in uses a constant-time comparison of the derived password value. The account email is normalized to lowercase. Registration validates a non-empty owner name, a basic email pattern, matching passwords, and a minimum length of eight characters.

The account database is local and is not encrypted as a whole. The application does not provide cloud synchronization, multi-device access, clinical access control, or a password-reset workflow.

## 6. Graphical User Interface and Application Integration

### 6.1 GUI Framework

The current application is built using Python's `tkinter` and `tkinter.ttk`. It uses a scrollable desktop dashboard, cards, a bottom navigation bar, shared colors, and modal input forms. The window attempts to maximize and adjusts its initial size to the available display.

| Current Tkinter component | Purpose | PyQt equivalent for a future migration |
| --- | --- | --- |
| `Tk`, `Frame` | Root window and interface containers | `QMainWindow`, `QWidget` |
| `Label` | Headings and record text | `QLabel` |
| `Entry` | Text and password fields | `QLineEdit` |
| `ttk.Combobox` | Species and month selections | `QComboBox` |
| `Button` | User actions and navigation | `QPushButton` |
| `Toplevel` | Add/edit modal forms | `QDialog` |
| `Canvas`, `ttk.Scrollbar` | Scrolling and progress visualization | `QScrollArea`, `QProgressBar`, chart/drawing widget |
| `messagebox` | Validation, confirmation and feedback | `QMessageBox` |

The PyQt equivalents are proposed migration targets only. No PyQt controls or Qt signals and slots are present in the inspected code.

### 6.2 Screens and Forms

| Screen / feature | Purpose and behavior |
| --- | --- |
| Sign In | Email and masked password input; validates against stored account |
| Create Account | Collects name, email, password and confirmation |
| Home | Active pet details, activity completion, next recorded appointment and care-note shortcut |
| Add/Edit Pet | Name, cat/dog dropdown, breed, age in years and months, condition |
| Therapy | Existing activity details and instructions; mark or undo completion |
| Progress | Completion percentage and existing wellness history; energy trend for up to seven recorded dates |
| Schedule | Recorded appointments sorted by date; directs owner to clinic for changes |
| Profile | Owner name and email, pet list, selection, editing, removal and logout |
| Personal Care Notes | Adds dated notes and displays previously recorded notes |
| Alerts | Displays upcoming recorded appointments and pending therapy activities in a dialog |

New accounts and pets start without preset therapy, wellness or appointment entries. Their corresponding screens display empty-state messages instead of fabricated records.

### 6.3 Shared Visual Design

| Token | Hex value | Role |
| --- | --- | --- |
| Background | `#F9F6EE` | Main canvas and page background |
| Navy | `#203D55` | Primary text and buttons |
| Coral | `#F3957E` | Highlights and progress accents |
| Mint | `#E6F2EC` | Selected navigation and supportive cards |
| Sand | `#F1E6D2` | Secondary cards and actions |
| White | `#FFFFFF` | Form and card surfaces |

### 6.4 Event Handling and Validation

Tkinter buttons call Python functions using their `command` callbacks. Widget bindings handle events such as resizing and mouse-wheel scrolling. Unlike PyQt, these are Tkinter callbacks rather than Qt signals and slots.

The reusable form collects and trims input values before passing them to the selected feature callback. A validation exception displays a warning and keeps the form open. The pet editor restricts species to Cat or Dog, years to integer values from 0 to 100 and additional months to 0 through 11. Pet name and species are required; breed and condition are optional in the current code.

```mermaid
sequenceDiagram
    actor Owner
    participant Form as Tkinter form
    participant App as App / pet feature
    participant DB as Database
    participant SQL as SQLite
    Owner->>Form: Enter pet details and click Save
    Form->>App: Submit input values
    alt Invalid input
        App-->>Form: ValueError
        Form-->>Owner: Validation warning
    else Valid input
        App->>App: Modify current account's pet list
        App->>DB: Save accounts
        DB->>SQL: Parameterized insert or replace
        SQL-->>DB: Transaction result
        App-->>Owner: Refresh Home or report save error
    end
```

### 6.5 Screenshot Evidence

Actual screenshots of a running desktop session were not available during this documentation review. Capture the following images locally and add them to a `screenshots/` directory at repository root. The links below are provided as an HTML comment so they do not create broken images in the current README; remove the comment markers after adding the corresponding files.

<!--
![Figure 1. Pet owner sign-in](screenshots/01-sign-in.png)
![Figure 2. Account registration](screenshots/02-registration.png)
![Figure 3. Home dashboard and active pet](screenshots/03-home.png)
![Figure 4. Add pet form](screenshots/04-add-pet.png)
![Figure 5. Therapy plan or empty state](screenshots/05-therapy.png)
![Figure 6. Recovery progress](screenshots/06-progress.png)
![Figure 7. Appointment schedule](screenshots/07-schedule.png)
![Figure 8. Profile and pet management](screenshots/08-profile.png)
![Figure 9. Personal care notes](screenshots/09-notes.png)
![Figure 10. Validation warning](screenshots/10-validation.png)
![Figure 11. Removal confirmation](screenshots/11-removal.png)
![Figure 12. SQLite verification](screenshots/12-sqlite.png)
-->

## 7. Implemented Functions and Complete Transaction

### 7.1 Example Transaction: Registering a Pet and Retrieving Its Record

1. Launch `PAWgress_Modular/main.py` and sign in to an existing account, or register a new account first.
2. From Home or Profile, choose **Add pet**.
3. Enter a pet name, select Cat or Dog, enter age in years and months, and optionally supply breed and condition.
4. Click **Save**. The form checks required values and the pet feature checks species and age constraints.
5. The new pet dictionary is appended to the account's pet list. Its therapy, wellness, appointment and note collections start empty, and the new pet becomes active.
6. The application saves the account data to SQLite and requests the Home screen.
7. Open Profile to review, select, or edit the new pet. To verify persistence, close the program, reopen it and sign in again.

If input is invalid, the form displays a warning. If a SQLite write fails, the application displays a save error; persistence must then be verified rather than assumed.

### 7.2 Progress Computation

The application computes therapy completion as completed activities divided by total recorded activities, multiplied by 100 and rounded. If there are no activities, completion is 0%. For example, completing three of four recorded activities yields 75%. This measures activity completion only; it is not a clinical recovery score.

## 8. Testing, Debugging and Results

### 8.1 Verification Method

The repository's source files were inspected through GitHub. Selected database, password-digest and pet-form functions were transcribed into an isolated Python test harness and executed with a temporary SQLite database. A simulated form captured the real validation callback without opening Tkinter windows. No production database or real account was modified. These are component-level observations, not end-to-end desktop tests. The full repository could not be cloned into the test environment, and GUI screenshots were not captured.

### 8.2 Observed Component Test Results

| ID | Feature | Input / precondition | Expected result | Observed actual result | Status / evidence |
| --- | --- | --- | --- | --- | --- |
| T01 | DB initialization | New temporary DB, no legacy file | Empty accounts table | `load()` returned `{}` | PASS; assertion and console |
| T02 | Create and retrieve account | Synthetic account with hashed credential | Record survives new DB instance | Reloaded record matched saved dictionary | PASS; equality assertion |
| T03 | Credential comparison | Correct and incorrect test passwords | Correct digest matches; incorrect does not | Both comparisons behaved as expected | PASS; assertion |
| T04 | Add pet | Milo, Dog, 2 years, 5 months | Persist new pet, select it, request Home | Milo persisted; active index 0; Home requested | PASS; callback and database checks |
| T05 | Invalid age | 12 additional months | Reject value | `ValueError` with allowed species/age ranges; existing pet count remained 1 | PASS; exception and DB check |
| T06 | Required name | Empty pet name | Reject value | `ValueError`: Please complete all required fields. | PASS; exception |
| T07 | Edit pet | Rename Milo to Milo Jr. | Persist revised record | Reloaded pet name was Milo Jr. | PASS; equality assertion |
| T08 | Nested record removal | Remove pet from list and save | Pet absent after reload | Reloaded pet list was empty | PASS; persistence only, not GUI confirmation |
| T09 | Account-level deletion investigation | Save an empty account dictionary after existing record | Determine whether omitted account is removed | Existing SQLite row remained | Limitation confirmed; assertion |

Recorded test output (component harness):

```text
T01 PASS: initialized, load returned {}
T02 PASS: account persisted and reloaded
T03 PASS: correct digest matched; wrong digest rejected
T04 PASS: Milo persisted, active=0, requested Home
T05 PASS: Select Cat or Dog and enter a valid age (0–100 years, 0–11 months).
T06 PASS: Please complete all required fields.
T07 PASS: edited name persisted
T08 PASS: removal from JSON persisted (list mutation only)
T09 LIMITATION CONFIRMED: save({}) leaves existing account row
```

### 8.3 Debugging / Verification Investigation

**Issue investigated:** Whether deletion of an account from the in-memory dictionary would also delete its SQLite row.

**Investigation:** The database write function was inspected and then tested by saving a synthetic account, followed by saving an empty dictionary. The existing row remained retrievable.

**Cause:** The persistence logic executes insert-or-replace operations for records that are present in the supplied dictionary. It does not issue a SQL deletion for absent keys.

**Result:** The nested pet-removal operation is supported through rewriting the owner's JSON, but account-row deletion is not implemented. No source fix was made as part of this documentation task. A future account-deletion feature should perform an explicitly authorized, parameterized deletion and include a reload test to confirm removal.

A second inspection confirmed that pet input validation is performed before mutation: invalid additional months and an empty pet name were both rejected in the component test harness.

### 8.4 Pending Desktop Verification

The following tests should be completed on the actual desktop application before submission. Replace the pending fields only with observed results and attach screenshots to the evidence PDF.

| ID | Feature | Procedure / input | Expected result | Actual result / status |
| --- | --- | --- | --- | --- |
| G01 | Registration | Create valid owner, then attempt duplicate email | First creation succeeds; duplicate warning appears | Pending local GUI test |
| G02 | Login | Wrong password, then correct password | Error first; dashboard opens on valid login | Pending local GUI test |
| G03 | Pet removal | Add a test pet, select Remove, cancel once, then confirm | Cancel preserves pet; confirmation removes it | Pending local GUI test |
| G04 | Persistence | Add/edit pet, restart, sign in | Saved profile reappears | Pending local GUI test |
| G05 | Notes | Submit blank note, then valid care note | Blank rejected; dated note is displayed | Pending local GUI test |
| G06 | Therapy / progress | Use an authorized test record with existing activities | Completion and undo update percentage correctly | Pending; requires existing therapy data |
| G07 | Schedule and alerts | Use authorized test data with upcoming appointments | Schedule and alerts display recorded information | Pending; requires existing appointment data |

## 9. Installation and Running the Application

### 9.1 Requirements

- Python 3 with Tkinter support and the standard `sqlite3` module.
- A graphical desktop environment (for example, Windows with Python installed).
- Write access to the application's database directory.
- Git, if cloning rather than downloading the repository ZIP.

The inspected source imports Python standard-library modules only. No third-party package installation is indicated by these files. The exact original Python version was not identified.

### 9.2 Setup

In a terminal or the VS Code integrated terminal, run:

```bash
git clone https://github.com/zenafijaurigueinarsao-gh/PAWgress---functional-pet-rehabilitation-management-system.git
cd PAWgress---functional-pet-rehabilitation-management-system
cd PAWgress_Modular
python main.py
```

On Windows, `py main.py` is an alternative when the Python launcher is installed. On systems using `python3`, use `python3 main.py`. If Tkinter is missing, install the Tkinter component appropriate for the operating system and Python distribution.

**Important:** Run the `main.py` inside `PAWgress_Modular`, not the root-level IDE sample script. A database file is created in the database directory when the application initializes if it does not exist. The same database should be retained between runs to preserve local records.

## 10. Conclusion, Limitations and Future Enhancements

PAWgress provides a modular, owner-facing foundation for pet rehabilitation record management. Its account and pet management functions, SQLite persistence, input validation, and rehabilitation information displays support the intended purpose of organizing pet care information. The component tests verified key persistence and validation behaviors without claiming that the entire GUI was executed successfully.

Current limitations and proposed improvements:

| Current limitation | Future enhancement (not implemented) |
| --- | --- |
| Tkinter rather than the required PyQt framework | Migrate screens to PyQt and document actual signals, slots and Qt widgets |
| No custom class inheritance or overriding hierarchy | Introduce appropriate view or service abstractions and demonstrate meaningful inheritance and polymorphism |
| Nested JSON rather than normalized entity tables | Introduce owner, pet, therapy, appointment and note tables with foreign keys |
| No account-row deletion | Add a confirmed deletion function and SQL DELETE with tests |
| New pets have empty therapy, wellness and appointment collections | Establish an authorized way to populate or import those records |
| No direct booking or clinical administration | Add appropriate clinic integration only if required by future scope |
| Local-only data storage and no password reset | Add secure recovery, backup and optional synchronization |
| Desktop interaction not verified in this review | Run full GUI tests and compile authentic screenshot evidence |

The current implementation demonstrates OOP organization, SQLite usage, and GUI integration, but it does not yet meet every Exam 3 requirement. The most important outstanding items are the required PyQt framework, explicit OOP inheritance/polymorphism evidence, and verified desktop screenshots.

## 11. References

- [PAWgress GitHub repository](https://github.com/zenafijaurigueinarsao-gh/PAWgress---functional-pet-rehabilitation-management-system) — primary source for implementation documentation.
- [Application entry point](PAWgress_Modular/main.py), [database implementation](PAWgress_Modular/database/database.py), [authentication](PAWgress_Modular/features/authentication/view.py), [pet management](PAWgress_Modular/features/pets/view.py), [shared GUI controls](PAWgress_Modular/features/common.py), and [dashboard](PAWgress_Modular/features/dashboard/view.py) — inspected application files.
- Python Software Foundation. [sqlite3 — DB-API 2.0 interface for SQLite databases](https://docs.python.org/3/library/sqlite3.html).
- Python Software Foundation. [tkinter — Python interface to Tcl/Tk](https://docs.python.org/3/library/tkinter.html).
- Python Software Foundation. [hashlib — Secure hashes and message digests](https://docs.python.org/3/library/hashlib.html).
- Riverbank Computing. [PyQt documentation](https://www.riverbankcomputing.com/static/Docs/PyQt6/) — reference for proposed migration, not an implemented dependency.
- CS 26 — Software Development Fundamentals. *Exam 3 (Weeks 6–7): Technical Documentation — Student Instructions*. Course-provided assessment guide.

---
