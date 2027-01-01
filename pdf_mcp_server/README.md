# PDF Utility MCP Server

This project starts a local MCP server that exposes safe PDF tools to MCP-compatible clients such as Claude Desktop. The server only allows access inside the workspace folder, which helps keep file operations contained and predictable.

## What the server can do

- Search all PDFs by meaning, with file and page references
- List PDF files in the workspace
- Read PDF metadata and page count
- Extract text from one or more pages
- Merge multiple PDFs into one file
- Split one PDF into single-page files
- Create a new PDF from selected pages
- Rotate selected pages
- Apply basic PDF optimization

## Requirements

- Python 3.10 or newer
- pip

## Setup

1. Open the project folder and create a virtual environment.

   Linux/macOS:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   PowerShell:

   ```powershell
   py -3 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install the dependencies.

   ```powershell
   pip install -r requirements.txt
   ```

3. Put your PDF files in the `workspace` folder. Create it if it does not exist.

4. Start the MCP server.

   ```powershell
   python server.py
   ```

## Using the server with an MCP client

A typical Claude Desktop configuration looks like this:

```json
{
  "mcpServers": {
    "pdf-utility": {
      "command": "python",
      "args": ["C:/absolute/path/to/pdf_mcp_server/server.py"]
    }
  }
}
```

Replace the path with the location of the server script on your machine.

## Example prompts

You can try prompts like these after the server is running:

```text
List all PDFs in the workspace.
```

```text
Search my PDFs: what is the notice period?
```

```text
Extract text from pages 1 to 2 of sample.pdf.
```

```text
Merge file1.pdf and file2.pdf into merged/output.pdf.
```

```text
Create a new PDF from pages 1, 3, and 5 of report.pdf.
```

## How search works

1. Text is extracted from each page and split into 200-word chunks that overlap by 40 words.
2. Chunks and the question are turned into vectors by `BAAI/bge-small-en-v1.5`, running locally on the CPU.
3. The closest chunks are returned with their file, page and similarity score.

Limitations:

- The best match is always returned, even when no PDF contains the answer, so check the score and the passage.
- Scanned PDFs without a text layer cannot be searched.
- Every search reads and embeds all PDFs again, so large collections will be slow.
- Without Docker, the model is downloaded on the first search.

## Running the tests

```bash
pip install -r requirements-dev.txt
python -m pytest -v
```

## Safety note

The server only accesses files inside the workspace folder. That prevents the LLM from reading or modifying unrelated files on your system.

