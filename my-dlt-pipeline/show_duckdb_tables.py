import duckdb

con = duckdb.connect("open_library_pipeline.duckdb")

print("SCHEMAS:")
print(con.execute("SELECT schema_name FROM information_schema.schemata").fetchall())

print("TABLES (default schema):")
print(con.execute("SHOW TABLES").fetchall())

# Also show tables in the dataset schema that dlt uses (if exists)
for schema in ["ds_open_library", "dlt", "main"]:
    try:
        rows = con.execute(
            "SELECT table_schema, table_name FROM information_schema.tables WHERE table_schema = ?",
            (schema,),
        ).fetchall()
        print(f"TABLES IN {schema}:", rows)
    except Exception as e:
        print(f"{schema} not available: {e}")
