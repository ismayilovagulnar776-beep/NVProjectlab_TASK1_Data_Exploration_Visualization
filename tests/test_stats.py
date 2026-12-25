```python
"""Automated tests for Titanic statistical functions."""

import pandas as pd
import pytest

from src.stats import (
    wilson_confidence_interval,
    calculate_survival_rate,
    calculate_group_survival,
    calculate_sex_survival,
)


@pytest.fixture
def sample_data():
    return pd.DataFrame(
        {
            "Sex": ["female", "female", "female", "male", "male", "male"],
            "Survived": [1, 1, 0, 1, 0, 0],
            "Pclass": [1, 1, 2, 3, 2, 3],
        }
    )


# ==========================================
# 1. Wilson Confidence Interval Tests
# ==========================================

def test_wilson_interval_valid():
    lower, upper = wilson_confidence_interval(74, 100)

    assert lower == pytest.approx(0.6462901055, abs=1e-4)
    assert upper == pytest.approx(0.8159530154, abs=1e-4)


def test_wilson_interval_zero_successes():
    lower, upper = wilson_confidence_interval(0, 100)

    assert lower == 0
    assert 0 < upper < 1


def test_wilson_interval_all_successes():
    lower, upper = wilson_confidence_interval(100, 100)

    assert 0 < lower < 1
    assert upper == pytest.approx(1.0)


def test_wilson_interval_invalid_total():
    with pytest.raises(ValueError):
        wilson_confidence_interval(5, 0)


def test_wilson_interval_negative_successes():
    with pytest.raises(ValueError):
        wilson_confidence_interval(-1, 10)


def test_wilson_interval_successes_greater_than_total():
    with pytest.raises(ValueError):
        wilson_confidence_interval(11, 10)


def test_wilson_interval_invalid_confidence():
    with pytest.raises(ValueError):
        wilson_confidence_interval(5, 10, confidence=1.0)


def test_wilson_interval_invalid_type():
    with pytest.raises(TypeError):
        wilson_confidence_interval(5.5, 10)


def test_wilson_interval_custom_confidence():
    lower, upper = wilson_confidence_interval(
        50, 100, confidence=0.90
    )

    assert lower == pytest.approx(0.4188477961, abs=1e-4)
    assert upper == pytest.approx(0.5811522039, abs=1e-4)


# ==========================================
# 2. Overall Survival Rate Tests
# ==========================================

def test_calculate_survival_rate(sample_data):
    result = calculate_survival_rate(sample_data)

    assert result["total_passengers"] == 6
    assert result["survivors"] == 3
    assert result["survival_rate"] == pytest.approx(0.5)

    expected_lower, expected_upper = wilson_confidence_interval(3, 6)

    assert result["ci_lower"] == pytest.approx(expected_lower)
    assert result["ci_upper"] == pytest.approx(expected_upper)


def test_survival_rate_empty_data():
    with pytest.raises(ValueError):
        calculate_survival_rate(pd.DataFrame())


def test_survival_rate_missing_column():
    data = pd.DataFrame({"Sex": ["female"]})

    with pytest.raises(ValueError):
        calculate_survival_rate(data)


def test_survival_rate_missing_values():
    data = pd.DataFrame({"Survived": [1, None]})

    with pytest.raises(ValueError):
        calculate_survival_rate(data)


def test_survival_rate_invalid_values():
    data = pd.DataFrame({"Survived": [1, 2]})

    with pytest.raises(ValueError):
        calculate_survival_rate(data)


def test_survival_rate_wrong_input_type():
    with pytest.raises(TypeError):
        calculate_survival_rate([1, 0, 1])


# ==========================================
# 3. Group Survival Tests
# ==========================================

def test_calculate_group_survival(sample_data):
    result = calculate_group_survival(sample_data, "Pclass")

    assert len(result) == 3
    assert "survival_rate" in result.columns
    assert "ci_lower" in result.columns
    assert "ci_upper" in result.columns

    result = result.set_index("group")

    # First class
    assert result.loc[1, "total_passengers"] == 2
    assert result.loc[1, "survivors"] == 2
    assert result.loc[1, "survival_rate"] == pytest.approx(1.0)

    # Second class
    assert result.loc[2, "total_passengers"] == 2
    assert result.loc[2, "survivors"] == 0
    assert result.loc[2, "survival_rate"] == pytest.approx(0.0)

    # Third class
    assert result.loc[3, "total_passengers"] == 2
    assert result.loc[3, "survivors"] == 1
    assert result.loc[3, "survival_rate"] == pytest.approx(0.5)


def test_group_survival_missing_column(sample_data):
    with pytest.raises(ValueError):
        calculate_group_survival(sample_data, "Age")


def test_group_survival_missing_values():
    data = pd.DataFrame(
        {
            "Sex": ["female", None],
            "Survived": [1, 0],
        }
    )

    with pytest.raises(ValueError):
        calculate_group_survival(data, "Sex")


def test_group_survival_invalid_column_type(sample_data):
    with pytest.raises(TypeError):
        calculate_group_survival(sample_data, 123)


def test_group_survival_empty_data():
    data = pd.DataFrame(columns=["Sex", "Survived"])

    with pytest.raises(ValueError):
        calculate_group_survival(data, "Sex")


# ==========================================
# 4. Sex-Based Survival Tests
# ==========================================

def test_calculate_sex_survival(sample_data):
    result = calculate_sex_survival(sample_data)

    assert len(result) == 2

    female = result[result["group"] == "female"].iloc[0]
    male = result[result["group"] == "male"].iloc[0]

    assert female["total_passengers"] == 3
    assert female["survivors"] == 2
    assert female["survival_rate"] == pytest.approx(2 / 3)

    assert male["total_passengers"] == 3
    assert male["survivors"] == 1
    assert male["survival_rate"] == pytest.approx(1 / 3)


def test_sex_survival_invalid_group():
    data = pd.DataFrame(
        {
            "Sex": ["female", "unknown"],
            "Survived": [1, 0],
        }
    )

    with pytest.raises(ValueError):
        calculate_sex_survival(data)


def test_sex_survival_missing_column():
    data = pd.DataFrame({"Survived": [1, 0]})

    with pytest.raises(ValueError):
        calculate_sex_survival(data)


def test_sex_survival_missing_values():
    data = pd.DataFrame(
        {
            "Sex": ["female", None],
            "Survived": [1, 0],
        }
    )

    with pytest.raises(ValueError):
        calculate_sex_survival(data)
```
