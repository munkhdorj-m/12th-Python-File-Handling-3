# File Handling with Exception Handling 2

Python File handling
https://drive.google.com/file/d/1sIv9rb6PizW9sfts9eVu0BkLYWLjysiT/view

Python Exception handling
https://drive.google.com/file/d/1JaPWKbfL4jOw8IPTJo67dFypR-BhDm3t/view?usp=sharing

**Rules for this assignment**

- **Every** function must use exception handling (`try` / `except:`). A test
  checks for it.
- Your program must **never crash** — catch the error and do what the exercise says.
- Functions **return** their answer. Only print the messages the exercise asks for.
- Always **close** a file when you have finished with it.

## Before you start: try / except

Put code that **might fail** inside `try:`. If it fails, Python jumps to
`except:` instead of crashing.

    try:
        File = open("data.txt", "r")
        print(File.read())
        File.close()
    except:
        print("File not found")

One `except:` catches **every** error, so it cannot tell you *which* thing
went wrong. If you need different messages, use a separate `try` for each step:

    try:
        Mark = int(Text)
    except:
        print("Not a number")
        return False
    try:
        File = open("marks.txt", "a")
        File.write(str(Mark) + "\n")
        File.close()
    except:
        print("Cannot save")
        return False

---

## Exercise 1

**Problem:**

`CountWords(FileName)`

- Return the number of **words** in the file
- Words are separated by spaces or new lines
- If the file does not exist, output `File not found` and return `-1`

*Hint:* `Text.split()` (with nothing in the brackets) splits on **any** spaces
and new lines, and ignores extra spaces.

**Example:**

`story.txt` contains:

    The cat sat
    on the mat

    Input:
      print(CountWords("story.txt"))
      print(CountWords("missing.txt"))

    Output:
      6
      File not found
      -1

---

## Exercise 2

**Problem:**

`AverageOfFile(FileName)`

The file holds one value on each line. Most are whole numbers, but some are not.

- Return the **average** of the whole numbers, rounded to 2 decimal places:
  `round(Total / Count, 2)`
- **Skip** any line that is not a whole number (use `try` / `except:` inside the loop)
- If there are **no** whole numbers, `Total / Count` divides by 0 and fails.
  Catch it, output `No numbers` and return `0`
- If the file does not exist, output `File not found` and return `-1`

**Example:**

`marks.txt` contains:

    10
    abc
    20

    Input:
      print(AverageOfFile("marks.txt"))
      print(AverageOfFile("words.txt"))
      print(AverageOfFile("missing.txt"))

    Output:
      15.0
      No numbers
      0
      File not found
      -1

(`words.txt` has no whole numbers in it.)

---

## Exercise 3

**Problem:**

`AddScore(FileName, Name, Score)`

`Score` is a **string**, as if the user typed it in, for example `"85"`.

- Change `Score` to an integer
- **Add** the line `Name,Score` to the **end** of the file — keep the old lines
- Return `True`
- If `Score` is not a whole number, output `Invalid score`, return `False`
  and write **nothing**
- If the file cannot be opened, output `Cannot save` and return `False`

*Hint:* use **two** `try` blocks — the first for `int(Score)`, the second for
the file. Do the first one **before** you open the file, so a bad score writes nothing.

**Example:**

`scores.txt` contains `Tom,40`.

    Input:
      print(AddScore("scores.txt", "Anu", "85"))
      print(AddScore("scores.txt", "Bat", "eighty"))
      print(AddScore("no_folder/scores.txt", "Anu", "85"))

    Output:
      True
      Invalid score
      False
      Cannot save
      False

`scores.txt` now contains:

    Tom,40
    Anu,85

---

## Exercise 4

**Problem:**

`FindScore(FileName, Name)`

Each line of the file should be `Name,Score`.

- Return the score (as an **integer**) of the first **valid** line for `Name`
- Return `-1` if `Name` is not found
- **Skip** bad lines — use `try` / `except:` inside the loop:
    - no comma (`Bold`) → `Parts[1]` fails
    - score is not a whole number (`Anu,abc`) → `int()` fails
- If the file does not exist, output `File not found` and return `-1`

**Example:**

`scores.txt` contains:

    Bold
    Anu,abc
    Nomin,70
    Anu,85

    Input:
      print(FindScore("scores.txt", "Nomin"))
      print(FindScore("scores.txt", "Anu"))
      print(FindScore("scores.txt", "Bold"))

    Output:
      70
      85
      -1

`Anu,abc` is skipped, so the answer for `Anu` comes from the line `Anu,85`.

*Hint:* do not close the file inside the loop unless you are returning straight away.
