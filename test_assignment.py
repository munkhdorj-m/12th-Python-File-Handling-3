import ast
import inspect
import textwrap

import pytest

import assignment


def uses_try(function):
    tree = ast.parse(textwrap.dedent(inspect.getsource(function)))
    for node in ast.walk(tree):
        if isinstance(node, ast.Try):
            return True
    return False


def make_file(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text)
    return str(path)


def read_file(path):
    file = open(path, "r")
    text = file.read()
    file.close()
    return text


def test1_count_words(tmp_path):
    path = make_file(tmp_path, "story.txt", "The cat sat\non the mat\n")
    assert assignment.CountWords(path) == 6
    path = make_file(tmp_path, "spaces.txt", "  Hello    world  \n\n  again ")
    assert assignment.CountWords(path) == 3


def test1_empty_file(tmp_path):
    path = make_file(tmp_path, "empty.txt", "")
    assert assignment.CountWords(path) == 0


def test1_file_not_found(tmp_path, capsys):
    assert assignment.CountWords(str(tmp_path / "missing.txt")) == -1
    assert capsys.readouterr().out == "File not found\n"
    assert uses_try(assignment.CountWords), "CountWords() must use try / except."


def test2_average(tmp_path):
    path = make_file(tmp_path, "marks.txt", "10\n20\n30\n")
    assert assignment.AverageOfFile(path) == 20
    path = make_file(tmp_path, "marks2.txt", "1\n2\n2\n")
    assert assignment.AverageOfFile(path) == 1.67


def test2_skips_bad_lines(tmp_path):
    path = make_file(tmp_path, "marks.txt", "10\nabc\n\n4.5\n-4\n20")
    assert assignment.AverageOfFile(path) == 8.67


def test2_no_numbers(tmp_path, capsys):
    path = make_file(tmp_path, "words.txt", "a\nb\n")
    assert assignment.AverageOfFile(path) == 0
    assert capsys.readouterr().out == "No numbers\n"
    path = make_file(tmp_path, "empty.txt", "")
    assert assignment.AverageOfFile(path) == 0
    assert capsys.readouterr().out == "No numbers\n"


def test2_file_not_found(tmp_path, capsys):
    assert assignment.AverageOfFile(str(tmp_path / "missing.txt")) == -1
    assert capsys.readouterr().out == "File not found\n"
    assert uses_try(assignment.AverageOfFile), "AverageOfFile() must use try / except."


def test3_add_score(tmp_path):
    path = str(tmp_path / "scores.txt")
    assert assignment.AddScore(path, "Anu", "85") == True
    assert read_file(path) == "Anu,85\n"
    assert assignment.AddScore(path, "Bat", "62") == True
    assert read_file(path) == "Anu,85\nBat,62\n"


def test3_keeps_old_lines(tmp_path):
    path = make_file(tmp_path, "scores.txt", "Tom,40\n")
    assert assignment.AddScore(path, "Saraa", "90") == True
    assert read_file(path) == "Tom,40\nSaraa,90\n"


def test3_invalid_score(tmp_path, capsys):
    path = make_file(tmp_path, "scores.txt", "Tom,40\n")
    assert assignment.AddScore(path, "Anu", "eighty") == False
    assert capsys.readouterr().out == "Invalid score\n"
    assert assignment.AddScore(path, "Bat", "7.5") == False
    assert capsys.readouterr().out == "Invalid score\n"
    assert read_file(path) == "Tom,40\n"


def test3_cannot_save(tmp_path, capsys):
    path = str(tmp_path / "no_folder" / "scores.txt")
    assert assignment.AddScore(path, "Anu", "85") == False
    assert capsys.readouterr().out == "Cannot save\n"
    assert uses_try(assignment.AddScore), "AddScore() must use try / except."


def test4_find_score(tmp_path):
    path = make_file(tmp_path, "scores.txt", "Anu,85\nBat,62\nTom,40\n")
    assert assignment.FindScore(path, "Anu") == 85
    assert assignment.FindScore(path, "Tom") == 40
    assert assignment.FindScore(path, "Saraa") == -1


def test4_skips_bad_lines(tmp_path):
    path = make_file(tmp_path, "scores.txt", "Bold\nAnu,abc\nNomin,70\nAnu,85\n")
    assert assignment.FindScore(path, "Nomin") == 70
    assert assignment.FindScore(path, "Anu") == 85
    assert assignment.FindScore(path, "Bold") == -1


def test4_file_not_found(tmp_path, capsys):
    assert assignment.FindScore(str(tmp_path / "missing.txt"), "Anu") == -1
    assert capsys.readouterr().out == "File not found\n"
    assert uses_try(assignment.FindScore), "FindScore() must use try / except."
