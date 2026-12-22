"""Load and validate project configuration.

The data contract is enforced here so a config edit cannot silently leak
post-treatment columns into the feature matrix.
"""

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG_PATH = REPO_ROOT / "configs" / "config.yaml"

FORBIDDEN_FEATURES = {"treatment", "exposure", "visit", "conversion"}


def load_config(path: Path | str = DEFAULT_CONFIG_PATH) -> dict:
    with open(path, encoding="utf-8") as f:
        config = yaml.safe_load(f)
    validate_config(config)
    return config


def validate_config(config: dict) -> None:
    data = config["data"]
    features = set(data["feature_cols"])
    leaked = features & FORBIDDEN_FEATURES
    if leaked:
        raise ValueError(f"Forbidden columns in feature_cols: {sorted(leaked)}")
    if data["treatment_col"] in features or data["outcome_col"] in features:
        raise ValueError("Treatment/outcome must not be features")
    if not 0 < config["split"]["test_size"] < 1:
        raise ValueError("split.test_size must be between 0 and 1")
