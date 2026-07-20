import duckdb

conn = duckdb.connect('logfire_pipeline.duckdb')
print(conn.execute('SELECT attributes FROM agent_traces.query LIMIT 5').fetchall())
