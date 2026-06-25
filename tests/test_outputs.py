import os
import json

def test_output_written():
    """1. Output is written to /app/report.json."""
    assert os.path.exists("/app/report.json")
    assert os.path.isfile("/app/report.json")

def test_output_valid_json():
    """2. Output is valid JSON."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert isinstance(data, dict)

def test_required_fields():
    """3. JSON contains exactly the required fields."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}

def test_values_computed():
    """4. Values are computed from /app/access.log."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"