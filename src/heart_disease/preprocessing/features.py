def impute_mode(df, column, mode_value=None):
    """
    Impute missing values in a column with the most frequent value.

    Parameters:
        df (pd.DataFrame): Input DataFrame.
        column (str): Column to impute.
        mode_value: Value used for imputation. If None, calculate
                    the mode from the input DataFrame.

    Returns:
        pd.DataFrame: DataFrame with missing values imputed.
    """
    if mode_value is None:
        mode_value = df[column].mode()[0]

    df = df.copy()
    df[column] = df[column].fillna(mode_value)

    return df