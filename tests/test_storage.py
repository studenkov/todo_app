import os
import json
from src.storage import load_data, save_data

def test_load_data_non_existent_file(temp_db):
    os.remove(temp_db)
    assert load_data(temp_db) == []

def test_load_data_empty_file(temp_db):
    with open(temp_db, 'w') as f:
        f.write("")
    assert load_data(temp_db) == []

def test_load_data_corrupted_json(temp_db):
    with open(temp_db, 'w') as f:
        f.write("{invalid json}")
    assert load_data(temp_db) == []

def test_save_and_load_valid_data(temp_db):
    test_data = [{"id": 1, "title": "Test"}]
    save_data(temp_db, test_data)
    assert load_data(temp_db) == test_data
