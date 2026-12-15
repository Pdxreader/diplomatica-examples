# Notebooks

- [`01-explore-the-diplomatica-factbook.ipynb`](01-explore-the-diplomatica-factbook.ipynb): load the open snapshot (Parquet) with pandas, build a tidy country table, rank, chart, and cite. Runs on Kaggle with the dataset attached, or anywhere else from Hugging Face.
- [`02-country-facts-api-and-mcp.ipynb`](02-country-facts-api-and-mcp.ipynb): call the free JSON API and the MCP server with plain `requests`. Needs internet (on Kaggle, turn it on in the notebook settings).

```bash
pip install pandas pyarrow matplotlib requests jupyter
jupyter lab
```
