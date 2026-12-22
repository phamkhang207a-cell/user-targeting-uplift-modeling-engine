from src.config import FORBIDDEN_FEATURES, load_config


def test_config_loads_and_contract_holds():
    config = load_config()
    data = config["data"]
    assert data["treatment_col"] == "treatment"
    assert data["outcome_col"] == "visit"
    assert not (set(data["feature_cols"]) & FORBIDDEN_FEATURES)


def test_paths_are_relative():
    config = load_config()
    for path in config["paths"].values():
        assert not path.startswith("/"), f"Path must be relative: {path}"
