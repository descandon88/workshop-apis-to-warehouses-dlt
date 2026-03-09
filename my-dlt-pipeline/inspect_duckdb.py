import duckdb

con = duckdb.connect('open_library_pipeline.duckdb')
print('schemas', con.execute("SELECT schema_name FROM information_schema.schemata").fetchall())
print('tables', con.execute("SELECT table_schema, table_name FROM information_schema.tables WHERE table_schema='ds_open_library'").fetchall())
print('books__author_name schema', con.execute('DESCRIBE ds_open_library.books__author_name').fetchall())
print('books schema', con.execute('DESCRIBE ds_open_library.books').fetchall())
