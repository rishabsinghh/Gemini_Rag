## Gemini File Search Demo (Python)

This project demonstrates how to:
- Create a Gemini File Search Store
- Upload a PDF into the store
- Query the document with the Gemini model using the File Search tool

Main script: `GeminiCode.py`

### Prerequisites
- Python 3.10+
- A Gemini API key

### Setup
1. Create and activate a virtual environment (Windows PowerShell):
   ```powershell
   python -m venv GEMINI_TEST
   .\GEMINI_TEST\Scripts\Activate.ps1
   ```

2. Install dependencies:
   ```powershell
   pip install google-genai python-dotenv
   ```

3. Add your API key in a `.env` file at the project root:
   ```env
   GEMINI_API_KEY=YOUR_API_KEY_HERE
   ```

4. Ensure the PDF exists at the expected path:
   - `docs/Rishab_Updated_Resume.pdf`

### Run
```powershell
python .\GeminiCode.py
```

On run, the script will:
- Create a File Search Store
- Upload and import your PDF
- Wait for the import operation to complete
- Query the model with File Search enabled

You’ll see console output for the operation status and active/pending documents before the query runs.

### Troubleshooting
- ImportError for `google.genai`: install/upgrade the SDK
  ```powershell
  pip install --upgrade google-genai
  ```
- 503 UNAVAILABLE (model overloaded): wait briefly and retry.
- No PDF context in the answer:
  - Verify the file path under `docs/`
  - Give indexing a few seconds (watch active/pending doc counts)
  - Ensure `tools` are passed via `config` with `types.FileSearch(file_search_store_names=[...])`

### Notes
- Keep secrets in `.env` and out of version control.
- If you rename/move the PDF, update the path in `GeminiCode.py` accordingly.
