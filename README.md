# Personal Journal Manager

Personal Journal Manager is a menu-based Python program for keeping a simple journal from the command line. You can add new entries, view all saved entries, search them by keyword and delete them all after a confirmation. Each entry is saved in `Journal.txt` with the date and time it was written, so it is still available the next time you run the program.

Run it using `python Project6.py`.

## Functions

All functions belong to the `AddtoFile` class.

- `__init__()` stores the text of the journal entry.
- `Adddata()` adds the entry to `Journal.txt` with a date and time stamp.
- `ViewData()` reads and displays all saved entries.
- `SearchEntries()` asks for a keyword and shows each matching line with its line number. The search is case-sensitive.
- `DeleteData()` clears all entries if you confirm with "yes".

## Screenshots

![Add, view and search](output1.png)
![Delete and exit](output2.png)
