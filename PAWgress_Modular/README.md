# PAWgress – Customer Edition (Modular)

A local Tkinter application for pet owners, based on the previous PAWgress Customer edition.

## Run on Windows
1. Extract the entire ZIP file into a writable folder.
2. Open that folder in VS Code (File > Open Folder).
3. Run `python main.py` in the terminal, or double-click `Run PAWgress.bat`.

Python 3 with Tkinter is required. No pip installation is necessary.

## Structure
- `main.py`: entry point and application state
- `database/database.py`: SQLite storage and migration
- `database/pawgress.db`: empty starter database; populated on first use
- `features/authentication`: owner sign-in and registration
- `features/accounts`: owner profile
- `features/pets`: register, edit, switch and remove pets
- `features/dashboard`: window layout, navigation and page routing
- `features/home`: rehabilitation overview
- `features/therapy`: view recorded activities and mark completion
- `features/progress`: completion and existing wellness records
- `features/appointments`: view recorded appointments
- `features/records`: personal care notes
- `features/notifications`: reminders
- `features/common.py`: reusable UI controls and forms
- `features/theme.py`: original PAWgress palette

200 physical lines of Python across all modules (including empty package initializers).

## Data
The SQLite database stores one JSON record per account. Passwords are salted PBKDF2 hashes. Pet data is local and is not encrypted. The database starts empty. If the database is empty and `pawgress_accounts.json` exists in your user home folder from the prior version, the app imports those records; the original file is not modified. Keep the database file when moving the project, and make backups while the app is closed. Run one instance at a time.

New pets start with no clinical records. Therapy, wellness and appointment data are displayed only when present in existing records; this prototype has no clinic connection. Removed customer controls (prescribing activities, medication editing, daily check-in, adding appointments and professional mode) have not been reintroduced. No sample accounts or pet records are included.

## Updated pet registration
Larger form controls, Cat/Dog species dropdown, and separate age in years and months (0–11). Existing ages stored in years, including decimals, remain readable. To update an existing installation without losing accounts or pet records, replace only `features/common.py`, `features/pets/view.py`, and `features/accounts/view.py` from this package. Keep your existing `database/pawgress.db`.

## Side-by-side age fields
The Add/Edit Pet forms now show Years and Months in equal-width columns under Age. Months is a read-only dropdown (0–11). To apply this layout to the previous Modular Updated version, replace only `features/common.py`. Keep the existing database.
