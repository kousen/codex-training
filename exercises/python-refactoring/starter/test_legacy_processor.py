import json
from pathlib import Path
from unittest.mock import Mock

import pytest

import legacy_processor
from legacy_processor import load_and_process, process, save_results


def test_filter_returns_active_records_in_file_order():
    sample = Path(__file__).with_name("sample_data.json")

    assert load_and_process(sample, "filter") == [
        {"id": 1, "name": "Ada", "status": "active"},
        {"id": 3, "name": "Lin", "status": "active"},
    ]


def test_missing_file_returns_empty_list(tmp_path):
    assert load_and_process(tmp_path / "missing.json", "filter") == []


def test_malformed_json_returns_empty_list(tmp_path):
    malformed = tmp_path / "malformed.json"
    with malformed.open("w", encoding="utf-8") as stream:
        stream.write("[{")

    assert load_and_process(malformed, "filter") == []


def test_transform_returns_records_with_processing_fields():
    records = [{"id": 1, "name": "Ada"}, {"id": 2, "name": "Grace"}]

    assert process(records, "transform") == [
        {"id": 1, "name": "Ada", "processed": True, "timestamp": "2024-01-01"},
        {"id": 2, "name": "Grace", "processed": True, "timestamp": "2024-01-01"},
    ]


def test_transform_adds_fields_without_mutating_original_record():
    record = {"id": 1, "name": "Ada"}
    records = [record]
    before = record.copy()

    result = process(records, "transform")

    assert record == before
    assert result == [{**before, "processed": True, "timestamp": "2024-01-01"}]


def test_validate_keeps_only_named_records_with_positive_ids_in_order():
    first = {"id": 2, "name": "Lin"}
    last = {"id": 1, "name": "Ada"}
    records = [first, {"id": 1}, {"name": "A"}, {"id": 1, "name": ""},
               {"id": 0, "name": "A"}, {"id": -1, "name": "A"}, last]
    assert process(records, "validate") == [first, last]


@pytest.mark.parametrize("mode", ["filter", "transform", "validate"])
def test_empty_input_returns_empty_list(mode):
    assert process([], mode) == []


@pytest.mark.parametrize("mode", [None, "unknown"])
def test_unrecognized_mode_returns_empty_list(mode):
    assert process([{"status": "active"}], mode) == []


def test_filter_skips_null_status():
    assert process([{"status": None}], "filter") == []


@pytest.mark.parametrize(("data", "mode", "error"), [
    (None, "filter", TypeError),
    ([None], "transform", TypeError),
    ([{"name": "Ada"}], "filter", KeyError),
    ([{"id": None, "name": "Ada"}], "validate", TypeError),
    ([{"id": 1, "name": None}], "validate", TypeError),
])
def test_valid_json_with_invalid_data_propagates_processing_error(tmp_path, data, mode, error):
    source = tmp_path / "input.json"
    source.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(error):
        load_and_process(source, mode)


def test_undecodable_file_returns_empty_list(tmp_path):
    source = tmp_path / "invalid.json"
    source.write_bytes(b'["\xff"]')
    assert load_and_process(source, "filter") == []


def test_save_propagates_write_errors(tmp_path):
    with pytest.raises(FileNotFoundError):
        save_results([], tmp_path / "absent" / "output.json")


def test_save_preserves_existing_file_on_serialization_error(tmp_path):
    destination = tmp_path / "output.json"
    previous = b"[1]\n"
    destination.write_bytes(previous)

    with pytest.raises(TypeError):
        save_results([object()], destination)

    assert destination.read_bytes() == previous


@pytest.mark.parametrize("has_input", [True, False])
def test_main_pipeline(tmp_path, monkeypatch, capsys, has_input):
    source = tmp_path / "input.json"
    destination = tmp_path / "output.json"
    paths = {"/tmp/input.json": source, "/tmp/output.json": destination}
    if has_input:
        source.write_text(json.dumps([
            {"id": 1, "name": "Ada", "status": "active"},
            {"id": 2, "name": "Grace", "status": "inactive"},
            {"id": 0, "name": "Lin", "status": "active"},
        ]), encoding="utf-8")

    fake_os = Mock()
    fake_os.path.exists.side_effect = lambda path: paths[path].exists()
    monkeypatch.setattr(legacy_processor, "os", fake_os)
    monkeypatch.setattr(legacy_processor, "open", lambda path, mode: paths[path].open(mode),
                        raising=False)
    legacy_processor.main()

    if has_input:
        assert capsys.readouterr().out == "Done! Processed 1 items\n"
        assert json.loads(destination.read_text()) == [
            {"id": 1, "name": "Ada", "status": "active",
             "processed": True, "timestamp": "2024-01-01"}
        ]
    else:
        assert capsys.readouterr().out == "File not found\n"
        assert not destination.exists()
