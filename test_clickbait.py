import pytest
from clickbait import filter_and_sort

def test_filter_and_sort():
    data = [
        {"title": "Video 1", "ctr": 20, "retention_rate": 30},
        {"title": "Video 2", "ctr": 10, "retention_rate": 50},
        {"title": "Video 3", "ctr": 18, "retention_rate": 35},
        {"title": "Video 4", "ctr": 25, "retention_rate": 22},
    ]
    result = filter_and_sort(data)
    assert len(result) == 3
    assert result[0][0] == "Video 4"