from datetime import datetime


def validate_data(df):

    # Remove negative values
    df = df[df['total_units'] >= 0]
    df = df[df['total_revenue'] >= 0]

    # Remove future dates
    df = df[df['date'] <= datetime.now()]

    return df