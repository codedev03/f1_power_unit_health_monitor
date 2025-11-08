# app/utils/preprocess.py
import pandas as pd

def align_features(df, model):
    """
    Align uploaded telemetry dataframe with model's training features.
    - Adds any missing columns with 0 or mean values.
    - Removes any extra columns.
    """

    # Expected features from model
    if not hasattr(model, "feature_names_in_"):
        raise ValueError("Model does not contain feature_names_in_. Retrain with sklearn ≥1.0")

    expected = list(model.feature_names_in_)
    current = list(df.columns)

    # Add missing columns
    for col in expected:
        if col not in current:
            df[col] = 0  # or np.nan, depending on preprocessing

    # Remove unseen columns
    df = df[expected]

    return df
