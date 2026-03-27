from google.cloud import bigquery

GCP_PROJECT = "project-e1d9225c-d061-4118-ac9"
DATASET = "bigquery-public-data.chicago_taxi_trips.taxi_trips"


def get_taxi_stats() -> dict:
    client = bigquery.Client(project=GCP_PROJECT)

    query = """
        WITH base AS (
            SELECT
                fare,
                trip_start_timestamp,
                trip_end_timestamp,
                pickup_community_area
            FROM `{dataset}`
            WHERE trip_start_timestamp >= '2023-01-01'
              AND trip_start_timestamp < '2024-01-01'
              AND fare IS NOT NULL
              AND trip_start_timestamp IS NOT NULL
              AND trip_end_timestamp IS NOT NULL
        ),
        overall AS (
            SELECT
                COUNT(*) AS total_trips,
                ROUND(AVG(fare), 2) AS avg_fare,
                ROUND(AVG(TIMESTAMP_DIFF(trip_end_timestamp, trip_start_timestamp, MINUTE)), 2) AS avg_duration_minutes
            FROM base
        ),
        area_counts AS (
            SELECT
                pickup_community_area,
                COUNT(*) AS trip_count
            FROM base
            GROUP BY pickup_community_area
        ),
        top_areas AS (
            SELECT ARRAY_AGG(STRUCT(pickup_community_area, trip_count) ORDER BY trip_count DESC LIMIT 5) AS top_pickup_areas
            FROM area_counts
        )
        SELECT
            overall.total_trips,
            overall.avg_fare,
            overall.avg_duration_minutes,
            top_areas.top_pickup_areas
        FROM overall
        CROSS JOIN top_areas
    """.format(dataset=DATASET)

    results = list(client.query(query).result())
    if not results:
        return {}

    row = results[0]
    top_areas = [
        {"area": r["pickup_community_area"], "trips": r["trip_count"]}
        for r in (row["top_pickup_areas"] or [])
    ]

    return {
        "total_trips": row["total_trips"],
        "avg_fare": row["avg_fare"],
        "avg_duration_minutes": row["avg_duration_minutes"],
        "top_pickup_areas": top_areas,
    }
