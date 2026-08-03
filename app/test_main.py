import pytest
from fastapi.testclient import TestClient

from app.main import app, reset_state

client = TestClient(app)


@pytest.fixture(autouse=True)
def _clean_state():
    reset_state()
    yield


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_create_and_get_note():
    resp = client.post("/notes", json={"title": "ilk not", "body": "içerik"})
    assert resp.status_code == 201
    note = resp.json()
    assert note["id"] == 1
    assert note["title"] == "ilk not"

    resp = client.get("/notes/1")
    assert resp.status_code == 200
    assert resp.json() == note


def test_list_notes():
    client.post("/notes", json={"title": "a"})
    client.post("/notes", json={"title": "b"})
    resp = client.get("/notes")
    assert resp.status_code == 200
    assert [n["title"] for n in resp.json()] == ["a", "b"]


def test_get_missing_note_returns_404():
    resp = client.get("/notes/99")
    assert resp.status_code == 404


def test_delete_note():
    client.post("/notes", json={"title": "silinecek"})
    resp = client.delete("/notes/1")
    assert resp.status_code == 204
    assert client.get("/notes/1").status_code == 404


def test_delete_missing_note_returns_404():
    resp = client.delete("/notes/99")
    assert resp.status_code == 404


def test_list_notes_filters_by_title_query():
    client.post("/notes", json={"title": "Alışveriş listesi"})
    client.post("/notes", json={"title": "Toplantı notu"})
    client.post("/notes", json={"title": "liste taslağı"})
    resp = client.get("/notes", params={"q": "liste"})
    assert resp.status_code == 200
    assert [n["title"] for n in resp.json()] == ["Alışveriş listesi", "liste taslağı"]


def test_list_notes_query_is_case_insensitive():
    client.post("/notes", json={"title": "Market Listesi"})

    resp = client.get("/notes", params={"q": "market"})
    assert resp.status_code == 200
    assert len(resp.json()) == 1

    resp = client.get("/notes", params={"q": "MARKET"})
    assert resp.status_code == 200
    assert len(resp.json()) == 1


def test_list_notes_without_query_returns_all():
    client.post("/notes", json={"title": "a"})
    client.post("/notes", json={"title": "b"})
    resp = client.get("/notes")
    assert resp.status_code == 200
    assert [n["title"] for n in resp.json()] == ["a", "b"]


def test_list_notes_query_with_no_match_returns_empty_list():
    client.post("/notes", json={"title": "a"})
    resp = client.get("/notes", params={"q": "zzz"})
    assert resp.status_code == 200
    assert resp.json() == []


def test_list_notes_empty_query_returns_all():
    client.post("/notes", json={"title": "a"})
    client.post("/notes", json={"title": "b"})
    resp = client.get("/notes", params={"q": ""})
    assert resp.status_code == 200
    assert [n["title"] for n in resp.json()] == ["a", "b"]


def test_list_notes_query_does_not_match_body():
    client.post("/notes", json={"title": "başlık", "body": "gizli kelime"})
    resp = client.get("/notes", params={"q": "gizli"})
    assert resp.status_code == 200
    assert resp.json() == []


def test_patch_note_updates_only_title():
    client.post("/notes", json={"title": "eski", "body": "gövde"})
    resp = client.patch("/notes/1", json={"title": "yeni"})
    assert resp.status_code == 200
    assert resp.json() == {"id": 1, "title": "yeni", "body": "gövde"}


def test_patch_note_updates_only_body():
    client.post("/notes", json={"title": "eski", "body": "gövde"})
    resp = client.patch("/notes/1", json={"body": "yeni gövde"})
    assert resp.status_code == 200
    assert resp.json() == {"id": 1, "title": "eski", "body": "yeni gövde"}


def test_patch_note_updates_both_fields():
    client.post("/notes", json={"title": "eski", "body": "gövde"})
    resp = client.patch("/notes/1", json={"title": "t2", "body": "b2"})
    assert resp.status_code == 200
    assert resp.json() == {"id": 1, "title": "t2", "body": "b2"}


def test_patch_note_persists_change():
    client.post("/notes", json={"title": "eski", "body": "gövde"})
    resp = client.patch("/notes/1", json={"title": "yeni"})
    assert resp.status_code == 200

    get_resp = client.get("/notes/1")
    assert get_resp.status_code == 200
    assert get_resp.json() == resp.json()


def test_patch_note_keeps_id():
    client.post("/notes", json={"title": "eski", "body": "gövde"})
    resp = client.patch("/notes/1", json={"title": "yeni"})
    assert resp.status_code == 200
    assert resp.json()["id"] == 1
    assert client.get("/notes/1").json()["id"] == 1


def test_patch_missing_note_returns_404():
    resp = client.patch("/notes/99", json={"title": "x"})
    assert resp.status_code == 404


def test_patch_note_with_empty_body_returns_422():
    client.post("/notes", json={"title": "eski", "body": "gövde"})
    resp = client.patch("/notes/1", json={})
    assert resp.status_code == 422
    assert client.get("/notes/1").json() == {
        "id": 1,
        "title": "eski",
        "body": "gövde",
    }


def test_patch_note_does_not_affect_other_notes():
    client.post("/notes", json={"title": "birinci", "body": "b1"})
    client.post("/notes", json={"title": "ikinci", "body": "b2"})

    resp = client.patch("/notes/1", json={"title": "güncel"})
    assert resp.status_code == 200
    assert client.get("/notes/2").json() == {
        "id": 2,
        "title": "ikinci",
        "body": "b2",
    }
