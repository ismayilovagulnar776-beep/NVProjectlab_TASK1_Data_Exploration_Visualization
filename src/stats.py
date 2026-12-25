
"""Statistical functions for Titanic survival analysis."""

import math
from numbers import Integral, Real
from statistics import NormalDist

import pandas as pd


def wilson_confidence_interval(successes, total, confidence=0.95):
    """
    Calculate the Wilson score confidence interval for a proportion.

    Returns:
        tuple: (lower_bound, upper_bound)
    """

    if not isinstance(successes, Integral) or isinstance(successes, bool):
        raise TypeError("Successes must be an integer.")

    if not isinstance(total, Integral) or isinstance(total, bool):
        raise TypeError("Total must be an integer.")

    successes = int(successes)
    total = int(total)

    if total <= 0:
        raise ValueError("Total must be greater than zero.")

    if successes < 0 or successes > total:
        raise ValueError("Successes must be between 0 and total.")

    if not isinstance(confidence, Real) or isinstance(confidence, bool):
        raise TypeError("Confidence must be numeric.")

    confidence = float(confidence)

    if not math.isfinite(confidence) or not 0 < confidence < 1:
        raise ValueError("Confidence must be between 0 and 1.")

    z = NormalDist().inv_cdf(1 - (1 - confidence) / 2)

    proportion = successes / total
    z_squared = z ** 2

    denominator = 1 + z_squared / total

    center = (
        proportion + z_squared / (2 * total)
    ) / denominator

    margin = (
        z * math.sqrt(
            proportion * (1 - proportion) / total
            + z_squared / (4 * total ** 2)
        )
    ) / denominator

    lower = max(0.0, center - margin)
    upper = min(1.0, center + margin)

    return lower, upper


def _validate_dataframe(data):
    """Check that the input is a non-empty pandas DataFrame."""

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if data.empty:
        raise ValueError("Dataset cannot be empty.")


def _validate_survived(data):
    """Validate the Survived column."""

    if "Survived" not in data.columns:
        raise ValueError("Dataset must contain a 'Survived' column.")

    if data["Survived"].isna().any():
        raise ValueError("Survived column contains missing values.")

    if not data["Survived"].isin([0, 1]).all():
        raise ValueError("Survived column must contain only 0 and 1.")


def calculate_survival_rate(data):
    """
    Calculate the overall Titanic survival rate and its 95% CI.
    """

    _validate_dataframe(data)
    _validate_survived(data)

    total = len(data)
    survivors = int(data["Survived"].sum())

    survival_rate = survivors / total

    lower, upper = wilson_confidence_interval(
        survivors,
        total,
        confidence=0.95
    )

    return {
        "total_passengers": total,
        "survivors": survivors,
        "survival_rate": survival_rate,
        "ci_lower": lower,
        "ci_upper": upper
    }


def calculate_group_survival(data, group_column):
    """
    Calculate survival statistics and 95% Wilson CI for each group.
    """

    _validate_dataframe(data)
    _validate_survived(data)

    if not isinstance(group_column, str) or not group_column:
        raise TypeError("group_column must be a non-empty string.")

    if group_column not in data.columns:
        raise ValueError(f"Missing required column: {group_column}")

    if data[group_column].isna().any():
        raise ValueError(
            f"{group_column} column contains missing values."
        )

    results = []

    for group, group_data in data.groupby(group_column, sort=True):
        total = len(group_data)
        survivors = int(group_data["Survived"].sum())

        survival_rate = survivors / total

        lower, upper = wilson_confidence_interval(
            survivors,
            total,
            confidence=0.95
        )

        results.append({
            "group": group,
            "total_passengers": total,
            "survivors": survivors,
            "survival_rate": survival_rate,
            "ci_lower": lower,
            "ci_upper": upper
        })

    return pd.DataFrame(results)


def calculate_sex_survival(data):
    """
    Calculate survival statistics separately for female and male passengers.
    """

    _validate_dataframe(data)

    if "Sex" not in data.columns:
        raise ValueError("Dataset must contain a 'Sex' column.")

    if data["Sex"].isna().any():
        raise ValueError("Sex column contains missing values.")

    if not data["Sex"].isin(["female", "male"]).all():
        raise ValueError(
            "Sex column must contain only 'female' and 'male'."
        )

    return calculate_group_survival(data, "Sex")
