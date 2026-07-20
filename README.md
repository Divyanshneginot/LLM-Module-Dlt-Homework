# LLM Zoomcamp DLT Workshop

This repository contains the completed Logfire & DLT integration homework for the DataTalksClub LLM Zoomcamp.

## Key Changes from the Starter Project

The primary difference between this repository and the original starter project is the **LLM Provider**. 

### Switched from OpenAI to Gemini
The original workshop project was built using OpenAI's models and required an `OPENAI_API_KEY`. To make this project more accessible and take advantage of generous free tiers, this repository has been fully migrated to use **Google Gemini**.

*   **Model Used:** `google:gemini-3.5-flash` (via `pydantic-ai`).
*   **Environment Variables:** Instead of an OpenAI key, this project requires a `GOOGLE_API_KEY` in your `.env` file to function.

Using `gemini-3.5-flash` allowed us to easily generate the necessary trace data without hitting the strict rate limits associated with the free tiers of other models or providers.

### DLT & Logfire Pipeline Fixes
In addition to the model switch, the `dlt` pipeline code inside `hw_dlt.ipynb` was updated with a custom REST API extractor to correctly fetch traces from the Logfire `/v1/query` endpoint. This bypasses the 422 errors and nested-JSON flattening issues that occur when using the default Logfire DLT source, ensuring the final DuckDB SQL queries execute successfully.

## Execution 
To run the project:
1. Ensure your `.env` has your `GOOGLE_API_KEY` and Logfire tokens.
2. Execute all cells sequentially in `hw_dlt.ipynb`.
