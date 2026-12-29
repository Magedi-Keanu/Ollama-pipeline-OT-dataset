
# IFS315 Exercise 3: Querying OT's Data with a Local LLM

This paired exercise extends the individual assignment's data pipeline by adding a local LLM, run with Ollama. Investors can ask plain-English questions about OT's historical operational data, drawn from Oracle APEX REST APIs, while the Python charts stay open. The model only answers questions about that data and politely declines anything else.

## Key requirements

- Ground the model in the API data and have it politely decline unrelated questions.
- Accept questions through a terminal loop that runs in a background thread alongside the charts.
- Keep data fetching, visualisation and LLM logic in separate modules.

