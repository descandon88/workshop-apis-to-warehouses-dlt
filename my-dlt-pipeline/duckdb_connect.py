import duckdb

con = duckdb.connect("open_library_pipeline.duckdb")

# ver tablas
print(con.sql("SHOW TABLES"))

# ver contenido
