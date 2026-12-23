from memo import add, done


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
