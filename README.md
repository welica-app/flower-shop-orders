# The flower orders

## Set up (about 25 minutes)

1. On the repository page, choose Code, then Download ZIP. Unpack it into its own folder.
2. Open the folder in a text editor that has a terminal, the window where you type commands. In Visual Studio Code, choose File, Open Folder, then Terminal, New Terminal.
3. Type `python3 --version`. You need 3.9 or newer. On Windows, always type `py -3` in place of `python3`. If Python is missing, get it from python.org, then open the editor again.
4. Type `python3 run.py test`. It must end with "1 of 1 passed".

SQLite, the small database behind the table, comes with Python.

**In the browser instead:** choose Code, Codespaces, Create codespace on main. Then do only step 4. You need a free GitHub account. Stop the codespace after each part, because the free hours have a limit. After the project, save your logbook elsewhere and delete the codespace, because a stopped one still uses storage.

Now go back to part 1. Do not open the other files yet.

## The commands

| Command | What it does |
|---|---|
| `python3 run.py load march` | empties the table, then loads one month |
| `python3 run.py sql count.sql` | runs the query in a file |
| `python3 run.py test` | runs your tests |
| `python3 run.py score march` | compares one month with the paper books |

In part 3, type `april` in place of `march`. After a change in `load.py`, load the month again.

The shops and their people are made up.
