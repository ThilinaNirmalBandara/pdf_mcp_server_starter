# PDF MCP Server Starter
![CI](https://github.com/ThilinaNirmalBandara/pdf_mcp_server_starter/actions/workflows/ci.yml/badge.svg)


This project contains a local MCP server for working with PDF files. The server provides safe, scriptable PDF tools and is designed to be run locally so you can operate on documents without uploading them to third-party services.

## Why I created this

I built this tool because using online PDF services can be slow, limiting, and frustrating: many sites force you through several steps, limit file size or usage, and often lock useful features behind subscriptions. This project gives you a local, private alternative you can run on your own machine so you can search, merge, extract, split, rotate, and inspect PDFs directly — no uploads, no paywalls, and no extra hassle.

Use this server when you want quick, scriptable PDF operations on files stored in the `pdf_mcp_server/workspace` folder, or when you want to integrate PDF workflows directly into an MCP-compatible client without relying on third-party online tools.

## Highlights

- **9 MCP tools** for searching, reading and editing PDFs
- **Semantic search** with a local embedding model, returning the file and page number of each passage
- **Runs offline in Docker** as a non-root user, with the model built into the image
- **File access limited to one folder**, with tests for path traversal
- **CI** runs the tests and builds the Docker image on every push to `main` and on pull requests

## Quick start with Docker

From the repository root:

```bash
docker build -t pdf-mcp-server pdf_mcp_server
mkdir -p ~/pdfs
claude mcp add pdf-utility -- docker run -i --rm --network none -v "$HOME/pdfs:/app/workspace" pdf-mcp-server
```

Put PDFs in `~/pdfs`, start Claude Code, and ask it to search or edit them. The container user has UID 1000, so `~/pdfs` must be writable by that user.

## Quick start without Docker

Put PDFs into `pdf_mcp_server/workspace`, then start the server.

Linux/macOS:

```bash
cd pdf_mcp_server
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python server.py
```

Windows (PowerShell):

```powershell
cd pdf_mcp_server
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python server.py
```

For full usage and examples see `pdf_mcp_server/README.md`.
