

def test_search_ignores_case():
    memos = []
    add(memos, "Read Docs")
    assert [m["id"] for m in search(memos, "docs")] == [1]
