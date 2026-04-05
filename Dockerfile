FROM python:3.12-slim

WORKDIR /app

# Install uv for fast dependency resolution
RUN pip install --no-cache-dir uv

# Copy project files
COPY pyproject.toml .
COPY src/ src/

# Install the package
RUN uv pip install --system --no-cache .

# Run the MCP server via stdio transport
ENTRYPOINT ["mcp-midtrans"]
