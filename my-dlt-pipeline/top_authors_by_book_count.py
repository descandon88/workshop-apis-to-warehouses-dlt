# %% [markdown]
# Top 10 Authors by Book Count (Open Library)
#
# This notebook uses **ibis** to query the DuckDB dataset produced by the
# `open_library_pipeline` dlt pipeline, and visualizes the top 10 authors by
# the number of books in the dataset.

# %%
# Ensure ibis has the DuckDB backend available.
try:
    import ibis
    import ibis.duckdb  # noqa: F401
except ModuleNotFoundError:
    import subprocess
    import sys

    subprocess.check_call([sys.executable, "-m", "pip", "install", "ibis-duckdb"])  # noqa: P204
    import ibis
    import ibis.duckdb  # noqa: F401

# %%
import pandas as pd

# Connect to the DuckDB file produced by the pipeline.
con = ibis.duckdb.connect("open_library_pipeline.duckdb")

# The pipeline stores all data in the `ds_open_library` schema.
books = con.table("books", schema="ds_open_library")
authors = con.table("books__author_name", schema="ds_open_library")

# Compute top authors by distinct book count.
# `books__author_name` uses `_dlt_parent_id` to reference the parent book row.
query = (
    authors
    .group_by("value")
    .aggregate(book_count=authors._dlt_parent_id.nunique())
    .order_by(ibis.desc("book_count"))
    .limit(10)
)

top_authors_df = query.execute()

top_authors_df

# %%
# Visualization (optional): bar plot of top authors.
try:
    import plotly.express as px

    fig = px.bar(
        top_authors_df,
        x="value",
        y="book_count",
        title="Top 10 Authors by Book Count",
        labels={"value": "Author", "book_count": "Book Count"},
    )
    fig.show()
except ModuleNotFoundError:
    print("plotly is not installed; install it to see an interactive bar chart.")
