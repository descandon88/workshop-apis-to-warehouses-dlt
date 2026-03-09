"""DLT pipeline to ingest NYC taxi data from a paginated REST API.

The API returns JSON pages (1,000 records per page). The pipeline will keep
requesting pages until it receives an empty page.
"""

import dlt
import requests

@dlt.source
def taxi_pipeline_source():
    """Source that yields taxi records from the paginated REST API."""

    @dlt.resource(write_disposition="append")
    def trips():
        base_url = "https://us-central1-dlthub-analytics.cloudfunctions.net/data_engineering_zoomcamp_api"
        page = 1

        while True:
            resp = requests.get(base_url, params={"page": page, "per_page": 1000})
            resp.raise_for_status()
            data = resp.json()

            # The API may wrap results in a field like `data`.
            if isinstance(data, dict) and "data" in data:
                items = data["data"]
            else:
                items = data

            # Stop when we reach an empty page
            if not items:
                break

            for item in items:
                yield item

            page += 1

    yield trips


pipeline = dlt.pipeline(
    pipeline_name="taxi_pipeline",
    destination="duckdb",
    refresh="drop_sources",
    progress="log",
)


if __name__ == "__main__":
    load_info = pipeline.run(taxi_pipeline_source())
    print(load_info)  # noqa: T201
