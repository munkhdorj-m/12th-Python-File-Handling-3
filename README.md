# File Handling 3 – One Field Per Line

Python File handling
https://drive.google.com/file/d/1sIv9rb6PizW9sfts9eVu0BkLYWLjysiT/view

Python Exception handling
https://drive.google.com/file/d/1JaPWKbfL4jOw8IPTJo67dFypR-BhDm3t/view?usp=sharing

**Rules for this assignment**

- **Every** function must use exception handling (`try` / `except:`). A test
  checks for it.
- Functions **return** their answer. Only print the messages the exercise asks for.
- Always **close** a file when you have finished with it.

## Before you start: reading one field per line

`players.txt` stores 2 lines for each player — name, then score:

    Anu
    85
    Bat
    62

**`readline()` reads the next line**

Each call to `File.readline()` reads **one** line and moves on to the next.
The line ends with `"\n"`, so always use `.strip()`:

    File = open("players.txt", "r")
    Name = File.readline().strip()          # "Anu"
    Score = int(File.readline().strip())    # 85
    Name = File.readline().strip()          # "Bat"

**The end of the file**

At the end of the file, `readline()` returns an **empty string** `""`.
So you can read records until the first field is `""`:

    Name = File.readline().strip()          # read the first field
    while Name != "":
        Score = int(File.readline().strip())    # read the other fields
        print(Name, Score)
        Name = File.readline().strip()      # read the NEXT first field

The last line inside the loop is very important. If you forget it, `Name` never
changes and the loop never ends.

**Storing the records**

Store each record as a list inside a list (a 2D list):

    Players.append([Name, Score])     →   [["Anu", 85], ["Bat", 62]]

**Writing one field per line**

Write each field followed by `"\n"`. Numbers must be changed to strings first:

    File.write(Name + "\n")
    File.write(str(Score) + "\n")

---

## Exercise 1

**Problem:**

`ReadPlayers(FileName)`

The file stores players, 2 lines for each player: **name**, **score**.
The number of players is not known.

- Return a 2D list `[[Name, Score], ...]` in the same order as the file
- `Score` must be an **integer**
- If the file does not exist, output `File not found` and return `[]`

**Example:**

`players.txt` contains:

    Anu
    85
    Bat
    62
    Tom
    40

    Input:
      print(ReadPlayers("players.txt"))
      print(ReadPlayers("missing.txt"))

    Output:
      [['Anu', 85], ['Bat', 62], ['Tom', 40]]
      File not found
      []

---

## Exercise 2

**Problem:**

`ReadQuestions(FileName)`

A quiz file stores questions, 3 lines for each question: **question**,
**answer**, **points**. The number of questions is not known.

The class `Question` is already written for you at the top of `assignment.py`:

    Question(Text, Answer, Points)
    GetText()     GetAnswer()     GetPoints()

- Create a `Question` object for each question in the file
- `Points` must be an **integer**. `Answer` stays a **string**
- Return a list of the `Question` objects, in the same order as the file
- If the file does not exist, output `File not found` and return `[]`

**Example:**

`questions.txt` contains:

    2*2
    4
    10
    Capital of Mongolia
    Ulaanbaatar
    20

    Input:
      Questions = ReadQuestions("questions.txt")
      print(len(Questions))
      print(Questions[1].GetText())
      print(Questions[1].GetPoints())

    Output:
      2
      Capital of Mongolia
      20

---

## Exercise 3

**Problem:**

`WritePlayers(FileName, Players)`

`Players` is a 2D list `[[Name, Score], ...]`.

- Write the players to the file, 2 lines for each player: **name**, **score**
  (the same format as Exercise 1)
- Any old contents of the file are **replaced**
- Return `True`
- If the file cannot be written, output `Cannot save` and return `False`

**Example:**

    Input:
      print(WritePlayers("new.txt", [["Anu", 85], ["Bat", 62]]))
      print(WritePlayers("no_folder/new.txt", [["Anu", 85]]))

    Output:
      True
      Cannot save
      False

`new.txt` now contains:

    Anu
    85
    Bat
    62

---

## Exercise 4

**Problem:**

`ReadEmployees(FileName)`

The file stores employees. **Not every employee has the same number of lines.**

- Every employee has: **employee ID**, **hourly pay**, then **job title**
- A manager also has a **bonus** line, between the hourly pay and the job title

For example, `employees.txt`:

    E01          ← employee ID
    12.5         ← hourly pay
    Cleaner      ← job title       (no bonus)
    E02          ← employee ID
    20           ← hourly pay
    150          ← bonus           (a manager)
    Manager      ← job title
    E03
    15.75
    Cook

Return a 2D list `[[ID, Pay, Title, Bonus], ...]`:

- `Pay` and `Bonus` are **real numbers** — use `float()`
- If an employee has no bonus, `Bonus` is `0`
- If the file does not exist, output `File not found` and return `[]`

**How do you know if the third line is a bonus or a job title?**

Try to change it to a number:

    Temp = File.readline().strip()
    try:
        Bonus = float(Temp)                 # it worked - Temp was a bonus,
        Title = File.readline().strip()     # so the title is on the next line
    except:
        Bonus = 0                           # it failed - Temp was the title
        Title = Temp

Here `try` / `except:` is not used for an error — it is used to **decide**
what the line is. (Cambridge used this in the 2023 Paper 4.)

**Example:**

    Input:
      print(ReadEmployees("employees.txt"))

    Output:
      [['E01', 12.5, 'Cleaner', 0], ['E02', 20.0, 'Manager', 150.0], ['E03', 15.75, 'Cook', 0]]

---
