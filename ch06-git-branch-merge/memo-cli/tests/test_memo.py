from memo import add, done, search


def test_add_assigns_id():
    memos = []
    add(memos, "buy milk")
    add(memos, "read docs")
    assert [m["id"] for m in memos] == [1, 2]


def test_done_marks_memo():
    memos = []
    add(memos, "buy milk")
    assert done(memos, 1)["done"] is True
    assert done(memos, 9) is None


def test_search():
    memos = []
    add(memos, "장보기")
    add(memos, "과제 제출")
    assert [m["id"] for m in search(memos, "과제")] == [2]
