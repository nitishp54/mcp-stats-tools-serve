from fastapi.testclient import TestClient

from src.api import app
from src.tools import cosine_similarity, summarize_numbers, z_score
from src.validation import repair_and_validate
from src.tools import SummarizeArgs


def test_summarize_numbers():
    result = summarize_numbers({"values": [1.0, 2.0, 3.0, 4.0]})
    assert result["mean"] == 2.5


def test_z_score():
    result = z_score({"value": 10.0, "values": [8.0, 9.0, 10.0, 11.0, 12.0]})
    assert abs(result["z_score"]) < 1.5


def test_cosine_similarity():
    result = cosine_similarity({"vec_a": [1.0, 0.0], "vec_b": [1.0, 0.0]})
    assert abs(result["cosine_similarity"] - 1.0) < 1e-6


def test_repair_string_numbers():
    args = repair_and_validate(SummarizeArgs, {"values": ["1", "2", "3", "4"]})
    assert args.values == [1.0, 2.0, 3.0, 4.0]


def test_rest_health():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert "summarize_numbers" in response.json()["tools"]
