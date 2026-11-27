from ais_public.core import Store, Task, verify_answer


def test_acceptance_and_restart(tmp_path):
    db = tmp_path / "state.sqlite3"
    store = Store(db)
    assert store.submit(Task("t1", "Return fixed value", "safe"))
    assert not store.submit(Task("t1", "Duplicate", "bad"))
    result = verify_answer(store, "t1", "safe")
    assert result.status == "ACCEPTED"
    assert Store(db).get("t1").status == "ACCEPTED"


def test_reject_unverified_claim(tmp_path):
    store = Store(tmp_path / "state.sqlite3")
    store.submit(Task("t2", "Verify", "expected"))
    result = verify_answer(store, "t2", "I completed everything")
    assert result.status == "REJECTED"


def test_unknown_task(tmp_path):
    store = Store(tmp_path / "state.sqlite3")
    try:
        verify_answer(store, "missing", "anything")
    except ValueError as error:
        assert "Unknown task" in str(error)
    else:
        raise AssertionError("Missing task must not verify")
