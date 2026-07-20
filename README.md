# LLM Zoomcamp DLT Workshop

This repository contains the completed Logfire & DLT integration homework for the DataTalksClub LLM Zoomcamp. 

## Key Changes from the Starter Project

The original starter notebook encountered several errors when executing the `dlt` pipeline (specifically a `422 Unprocessable Entity` and `Binder Error`). This repository includes several fixes to make the pipeline run flawlessly end-to-end:

### 1. Model Selection Update
- **File Changed:** `agent.py`
- **Issue:** The original project used `gemini-2.0-flash`, which consistently hit Google's free-tier `429 Too Many Requests` rate limits. 
- **Fix:** Switched the `pydantic-ai` model definition to use `google:gemini-3.5-flash`, which has a higher rate limit quota and allows the data generation to execute without timing out.

### 2. Logfire REST API Configuration Fix
- **File Changed:** `hw_dlt.ipynb` (Cell 2)
- **Issue:** The `dlt` pipeline originally passed an empty REST API configuration to the Logfire `/v1/query` endpoint, which returned a `422 Unprocessable Entity` error. Logfire requires the project ID and the actual SQL string.
- **Fix:** Replaced the default `RESTAPIConfig` wrapper with a custom Python `@dlt.source` generator. It correctly issues a `requests.get()` to the Logfire query endpoint with `project_id` and `sql` arguments to retrieve the traces.

### 3. OpenTelemetry JSON Unflattening
- **File Changed:** `hw_dlt.ipynb` (Cell 2)
- **Issue:** The final DuckDB SQL query in the homework explicitly runs `json_extract(attributes, '$.gen_ai.usage.input_tokens')`. By default, `dlt` automatically flattens nested JSON objects, converting the `attributes` column into separate columns like `attributes__gen_ai_usage_input_tokens`. This caused DuckDB to throw a `Binder Error: Referenced column "attributes" not found in FROM clause`.
- **Fix:** Added a custom `unflatten` parsing logic to the `dlt` source generator. It detects OpenTelemetry dot-separated keys (e.g., `gen_ai.usage.input_tokens`) and un-flattens them back into deeply nested dictionaries. It then serializes the entire dictionary using `json.dumps()` so that `dlt` treats it as a standard string column, making the DuckDB `json_extract()` query work perfectly without changing the provided SQL.

## Execution 
To run the project, execute all cells sequentially in `hw_dlt.ipynb`.
