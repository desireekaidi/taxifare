"""
Reusable building blocks of the TaxiFare preprocessing pipeline.

These functions were moved out of the data scientist's notebook so that the
trained pipeline can be loaded again (for example by the API). A saved pipeline
only stores the *names* of these functions, so they must be importable from
this module.
"""

import math

import numpy as np
import pandas as pd


# Column names of the pickup and dropoff coordinates, in the order used by the
# distance functions below
lonlat_features = ["pickup_latitude", "pickup_longitude", "dropoff_latitude", "dropoff_longitude"]

# Bounds used to scale the number of days since 2009-01-01 to roughly 0-1
timedelta_min = 0
timedelta_max = 2190  # Our model may extend in the future. No big deal if the scaled data extend slightly beyond 1.0


def scale_passenger(p):
    """
    Scale the number of passengers to the range 0 to 1.

    Args:
        p: Number of passengers (a number, Series or DataFrame column).

    Returns:
        The scaled value(s), using a fixed minimum of 0 and a maximum of 8 passengers.
    """
    p_min = 0.
    p_max = 8.
    p_scaled = (p - p_min) / (p_max - p_min)
    return p_scaled


def transform_time_features(X: pd.DataFrame) -> pd.DataFrame:
    """
    Create time features from the pickup datetime.

    Args:
        X: DataFrame (or Series) containing the column "pickup_datetime".

    Returns:
        A DataFrame with the columns hour_sin, hour_cos, day_of_week, month_sin,
        month_cos and timedelta (days since 2009-01-01). Hour and month are
        encoded as sine and cosine because time is cyclical. All times are
        converted to New York time first.
    """
    if isinstance(X, pd.Series):
        X = X.to_frame()

    pickup_dt = pd.to_datetime(X["pickup_datetime"], utc=True)
    timedelta = (pickup_dt - pd.Timestamp('2009-01-01T00:00:00', tz='UTC')) / pd.Timedelta(1, 'D')

    pickup_dt_ny = pickup_dt.dt.tz_convert("America/New_York").dt

    dow = pickup_dt_ny.weekday
    hour = pickup_dt_ny.hour
    month = pickup_dt_ny.month

    hour_sin = np.sin(2 * math.pi / 24 * hour)
    hour_cos = np.cos(2 * math.pi / 24 * hour)

    month_sin = np.sin(2 * math.pi / 12 * month)
    month_cos = np.cos(2 * math.pi / 12 * month)

    return pd.DataFrame({
        'hour_sin': hour_sin,
        'hour_cos': hour_cos,
        'day_of_week': dow,
        'month_sin': month_sin,
        'month_cos': month_cos,
        'timedelta': timedelta
    }, index=X.index)


def scale_timedelta(timedelta):
    """
    Scale the number of days since 2009-01-01 to roughly 0 to 1.

    Args:
        timedelta: Days since 2009-01-01.

    Returns:
        The scaled value(s), using timedelta_min and timedelta_max.
    """
    scaled = (timedelta - timedelta_min) / (timedelta_max - timedelta_min)
    return scaled


def manhattan_distance_vectorized(df: pd.DataFrame, start_lat: str, start_lon: str, end_lat: str, end_lon: str) -> dict:
    """
    Calculate the Manhattan distance in km between two points on the earth (specified in decimal degrees).
    Vectorized version for pandas df
    """
    earth_radius = 6371

    lat_1_rad, lon_1_rad = np.radians(df[start_lat]), np.radians(df[start_lon])
    lat_2_rad, lon_2_rad = np.radians(df[end_lat]), np.radians(df[end_lon])

    dlon_rad = lon_2_rad - lon_1_rad
    dlat_rad = lat_2_rad - lat_1_rad

    manhattan_rad = np.abs(dlon_rad) + np.abs(dlat_rad)
    manhattan_km = manhattan_rad * earth_radius

    return manhattan_km


def manhattan_distance_for_pipe(df):
    """
    Compute the Manhattan distance for use inside a scikit-learn pipeline.

    Args:
        df: DataFrame containing the four columns listed in lonlat_features.

    Returns:
        A DataFrame with one column "distance" (in km).
    """
    distance = manhattan_distance_vectorized(df, *lonlat_features)
    return pd.DataFrame({'distance': distance})


def scale_distance(dist):
    """
    Scale the distance (in km) to the range 0 to 1.

    Args:
        dist: Distance in km.

    Returns:
        The scaled value(s), using a fixed minimum of 0 and a maximum of 100 km.
    """
    dist_min = 0
    dist_max = 100
    scaled = (dist - dist_min) / (dist_max - dist_min)
    return scaled
