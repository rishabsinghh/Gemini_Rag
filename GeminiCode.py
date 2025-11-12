import google.genai as genai
from google.genai import types
import time
import os
import dotenv
dotenv.load_dotenv()
GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=GOOGLE_API_KEY)
# Create the File Search store with an optional display name
file_search_store = client.file_search_stores.create(config={'display_name': 'test-file-search-store'})

# Upload and import a file into the File Search store, supply a file name which will be visible in citations
operation = client.file_search_stores.upload_to_file_search_store(
  file='./docs/Rishab_Updated_Resume.pdf',
  file_search_store_name=file_search_store.name,
  config={
      'display_name' : 'display-test-file',
  }
)

# Wait until import is complete
while not operation.done:
    time.sleep(5)
    operation = client.operations.get(operation)

# Check if operation was successful
if hasattr(operation, 'error') and operation.error:
    raise Exception(f"File upload failed: {operation.error}")

print(f"File upload completed. Operation: {operation.name}")

# Give a moment for indexing to complete
time.sleep(2)

# Verify the file search store has active documents
store_info = client.file_search_stores.get(name=file_search_store.name)
print(f"Active documents: {store_info.active_documents_count}")
print(f"Pending documents: {store_info.pending_documents_count}")

if store_info.active_documents_count == 0:
    print("Warning: No active documents in the file search store. Waiting a bit longer...")
    time.sleep(10)
    store_info = client.file_search_stores.get(name=file_search_store.name)
    print(f"Active documents after wait: {store_info.active_documents_count}")

# Ask a question about the file
print(f"Using file search store: {file_search_store.name}")
print("Generating response with file search...")

# --- CORRECTED PART ---
# Create a GenerativeModel instance with the specified model and tools
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="""Where did Rishab Singh intern? """,
    config=types.GenerateContentConfig(
        tools=[
            types.Tool(
                file_search=types.FileSearch(
                    file_search_store_names=[file_search_store.name]
                )
            )
        ]
    )
)
print("\nResponse:")
print(response.text)