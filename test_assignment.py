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


def question_data(questions):
    result = []
    for question in questions:
        result.append([question.GetText(), question.GetAnswer(), question.GetPoints()])
    return result


def test1_read_players(tmp_path):
    path = make_file(tmp_path, "players.txt", "Anu\n85\nBat\n62\nTom\n40\n")
    assert assignment.ReadPlayers(path) == [["Anu", 85], ["Bat", 62], ["Tom", 40]]


def test1_any_number_of_players(tmp_path):
    path = make_file(tmp_path, "one.txt", "Saraa\n90")
    assert assignment.ReadPlayers(path) == [["Saraa", 90]]
    text = ""
    expected = []
    for x in range(12):
        text = text + "P" + str(x) + "\n" + str(x * 5) + "\n"
        expected.append(["P" + str(x), x * 5])
    path = make_file(tmp_path, "many.txt", text)
    assert assignment.ReadPlayers(path) == expected


def test1_empty_file(tmp_path):
    path = make_file(tmp_path, "empty.txt", "")
    assert assignment.ReadPlayers(path) == []


def test1_file_not_found(tmp_path, capsys):
    assert assignment.ReadPlayers(str(tmp_path / "missing.txt")) == []
    assert capsys.readouterr().out == "File not found\n"
    assert uses_try(assignment.ReadPlayers), "ReadPlayers() must use try / except."


def test2_read_questions(tmp_path):
    path = make_file(tmp_path, "questions.txt", "2*2\n4\n10\n3+5\n8\n5\nCapital of Mongolia\nUlaanbaatar\n20\n")
    questions = assignment.ReadQuestions(path)
    assert len(questions) == 3
    assert question_data(questions) == [
        ["2*2", "4", 10],
        ["3+5", "8", 5],
        ["Capital of Mongolia", "Ulaanbaatar", 20],
    ]


def test2_objects(tmp_path):
    path = make_file(tmp_path, "questions.txt", "1+1\n2\n3")
    questions = assignment.ReadQuestions(path)
    assert len(questions) == 1
    assert isinstance(questions[0], assignment.Question)
    assert questions[0].GetPoints() == 3


def test2_file_not_found(tmp_path, capsys):
    assert assignment.ReadQuestions(str(tmp_path / "missing.txt")) == []
    assert capsys.readouterr().out == "File not found\n"
    assert uses_try(assignment.ReadQuestions), "ReadQuestions() must use try / except."


def test3_write_players(tmp_path):
    path = str(tmp_path / "new.txt")
    assert assignment.WritePlayers(path, [["Anu", 85], ["Bat", 62]]) == True
    assert read_file(path) == "Anu\n85\nBat\n62\n"


def test3_replaces_old_file(tmp_path):
    path = make_file(tmp_path, "new.txt", "Old\n1\nOld\n2\n")
    assert assignment.WritePlayers(path, [["Tom", 7]]) == True
    assert read_file(path) == "Tom\n7\n"
    assert assignment.WritePlayers(path, []) == True
    assert read_file(path) == ""


def test3_cannot_save(tmp_path, capsys):
    path = str(tmp_path / "no_folder" / "new.txt")
    assert assignment.WritePlayers(path, [["Anu", 85]]) == False
    assert capsys.readouterr().out == "Cannot save\n"
    assert uses_try(assignment.WritePlayers), "WritePlayers() must use try / except."


def test4_read_employees(tmp_path):
    text = "E01\n12.5\nCleaner\nE02\n20\n150\nManager\nE03\n15.75\nCook\n"
    path = make_file(tmp_path, "employees.txt", text)
    assert assignment.ReadEmployees(path) == [
        ["E01", 12.5, "Cleaner", 0],
        ["E02", 20.0, "Manager", 150.0],
        ["E03", 15.75, "Cook", 0],
    ]


def test4_bonus_records_in_a_row(tmp_path):
    text = "E10\n30\n200.5\nDirector\nE11\n25\n99\nManager\nE12\n10\nHelper"
    path = make_file(tmp_path, "employees.txt", text)
    assert assignment.ReadEmployees(path) == [
        ["E10", 30.0, "Director", 200.5],
        ["E11", 25.0, "Manager", 99.0],
        ["E12", 10.0, "Helper", 0],
    ]


def test4_no_bonus_at_all(tmp_path):
    path = make_file(tmp_path, "employees.txt", "E01\n12\nCleaner\nE02\n14\nCook\n")
    assert assignment.ReadEmployees(path) == [
        ["E01", 12.0, "Cleaner", 0],
        ["E02", 14.0, "Cook", 0],
    ]
    path = make_file(tmp_path, "empty.txt", "")
    assert assignment.ReadEmployees(path) == []


def test4_file_not_found(tmp_path, capsys):
    assert assignment.ReadEmployees(str(tmp_path / "missing.txt")) == []
    assert capsys.readouterr().out == "File not found\n"
    assert uses_try(assignment.ReadEmployees), "ReadEmployees() must use try / except."
