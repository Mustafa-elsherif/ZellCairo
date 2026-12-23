import pandas as pd

def exposure(f, start, end):
    """Expected departures from trip origins within a half-open window."""
    def seconds(key):
        return pd.to_timedelta(f[key]).dt.total_seconds()
    duration = seconds('end_time').clip(upper=end*3600) - seconds('start_time').clip(lower=start*3600)
    return (duration.clip(lower=0) / f.headway_secs.where(f.headway_secs > 0)).groupby(f.trip_id).sum()
