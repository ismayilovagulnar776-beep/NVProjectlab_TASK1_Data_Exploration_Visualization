
import math

import pandas as pd


def wilson_confidence_interval(successes, total, confidence=0.95):
    """
    Calculate the Wilson confidence interval for a proportion.

    Parameters:
        successes: Number of successful outcomes.
        total: Total number of observations.
        confidence: Confidence level (default: 95%).

    Returns:
        Tuple containing lower and upper confidence limits.
    """

    if not isinstance(successes, int) or isinstance(successes, bool):
        raise TypeError("Successes must be an integer.")

    if not isinstance(total, int) or isinstance(total, bool):
        raise TypeError("Total must be an integer.")

    if total <= 0:
        raise ValueError("Total must be greater than zero.")

    if successes < 0 or successes > total:
        raise ValueError("Successes must be between 0 and total.")

    if not isinstance(confidence, (int, float)) or isinstance(confidence, bool):
        raise TypeError("Confidence must be numeric.")

    if not math.isfinite(confidence) or not 0 < confidence < 1:
        raise ValueError("Confidence must be between 0 and 1.")

    # Z-scores for commonly used confidence levels
    z_scores = {
        0.90: 1.6448536269514722,
        0.95: 1.959963984540054,
        0.99: 2.5758293035489004
    }

    if confidence not in z_scores:
        raise ValueError(
            "Supported confidence levels are 0.90, 0.95 and 0.99."
        )

    z = z_scores[confidence]

    proportion = successes / total

    denominator = 1 + (z ** 2 / total)

    center = (
        proportion + (z ** 2 / (2 * total))
    ) / denominator

    margin = (
        z * math.sqrt(
            (proportion * (1 - proportion) / total)
            + (z ** 2 / (4 * total ** 2))
        )
    ) / denominator

    lower_bound = center - margin
    upper_bound = center + margin

    return lower_bound, upper_bound


def calculate_survival_rate(data):
    """
    Calculate the overall survival rate.
    """

    if "Survived" not in data.columns:
        raise ValueError("Dataset must contain a 'Survived' column.")

    if data.empty:
        raise ValueError("Dataset cannot be empty.")

    if data["Survived"].isna().any():
        raise ValueError("Survived column contains missing values.")

    if not data["Survived"].isin([0, 1]).all():
        raise ValueError("Survived column must contain only 0 and 1.")

    total = len(data)
    survivors = int(data["Survived"].sum())

    return {
        "total_passengers": total,
        "survivors": survivors,
        "survival_rate": survivors / total
    }


def calculate_group_survival(data, group_column):
    """
    Calculate survival statistics for each group.

    Returns survival count, total passengers, survival rate,
    and Wilson confidence interval.
    """

    required_columns = [group_column, "Survived"]

    for column in required_columns:
        if column not in data.columns:
            raise ValueError(f"Missing required column: {column}")

    if data.empty:
        raise ValueError("Dataset cannot be empty.")

    if data[required_columns].isna().any().any():
        raise ValueError("Required columns contain missing values.")

    if not data["Survived"].isin([0, 1]).all():
        raise ValueError("Survived column must contain only 0 and 1.")

    results = []

    for group, group_data in data.groupby(group_column):
        total = len(group_data)
        survivors = int(group_data["Survived"].sum())

        survival_rate = survivors / total

        lower, upper = wilson_confidence_interval(
            successes=survivors,
            total=total,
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

    if "Sex" not in data.columns:
        raise ValueError("Dataset must contain a 'Sex' column.")

    if data.empty:
        raise ValueError("Dataset cannot be empty.")

    if data["Sex"].isna().any():
        raise ValueError("Sex column contains missing values.")

    if not data["Sex"].isin(["female", "male"]).all():
        raise ValueError("Sex column must contain 'female' and 'male'.")

    return calculate_group_survival(data, "Sex")

