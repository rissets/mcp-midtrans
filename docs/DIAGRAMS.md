# MCP Midtrans — Architecture & Workflow Diagrams

All diagrams use dark backgrounds with white/light text for readability.

---

## 1. System Architecture

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'primaryColor': '#1a1a2e', 'primaryTextColor': '#e0e0e0', 'primaryBorderColor': '#6c63ff', 'lineColor': '#6c63ff', 'secondaryColor': '#16213e', 'tertiaryColor': '#0f3460', 'noteBkgColor': '#1a1a2e', 'noteTextColor': '#e0e0e0', 'fontSize': '14px'}}}%%
graph TB
    subgraph CLIENT["🖥️ AI Client"]
        style CLIENT fill:#1a1a2e,stroke:#6c63ff,stroke-width:2px,color:#e0e0e0
        VSCODE["VS Code + Copilot"]
        CLAUDE_CODE["Claude Code"]
        CLAUDE_DESKTOP["Claude Desktop"]
        CURSOR["Cursor"]
    end

    subgraph MCP_SERVER["⚡ MCP Midtrans Server"]
        style MCP_SERVER fill:#0f3460,stroke:#6c63ff,stroke-width:2px,color:#e0e0e0
        FASTMCP["FastMCP Runtime<br/>(stdio transport)"]
        
        subgraph TOOLS["🔧 MCP Tools (10)"]
            style TOOLS fill:#16213e,stroke:#00d2ff,stroke-width:1px,color:#e0e0e0
            T1["midtrans_get_documentation_map"]
            T2["midtrans_get_documentation"]
            T3["midtrans_get_payment_method_guide"]
            T4["midtrans_get_json_object_schema"]
            T5["midtrans_get_status_codes"]
            T6["midtrans_get_code_example"]
            T7["midtrans_search_documentation"]
            T8["midtrans_get_charge_example"]
            T9["midtrans_get_notification_handler"]
            T10["midtrans_get_snap_integration"]
        end

        subgraph KB["📚 Knowledge Base"]
            style KB fill:#16213e,stroke:#ff6b6b,stroke-width:1px,color:#e0e0e0
            D1["API Reference"]
            D2["Payment Methods (15+)"]
            D3["Code Examples (5 langs)"]
            D4["JSON Schemas (14)"]
            D5["Webhook Guides"]
            D6["Status Codes"]
        end
    end

    VSCODE -->|"stdio"| FASTMCP
    CLAUDE_CODE -->|"stdio"| FASTMCP
    CLAUDE_DESKTOP -->|"stdio"| FASTMCP
    CURSOR -->|"stdio"| FASTMCP
    FASTMCP --> TOOLS
    TOOLS --> KB
```

---

## 2. MCP Tool Request Flow

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'primaryColor': '#1a1a2e', 'primaryTextColor': '#e0e0e0', 'primaryBorderColor': '#6c63ff', 'lineColor': '#00d2ff', 'secondaryColor': '#16213e', 'tertiaryColor': '#0f3460', 'fontSize': '14px'}}}%%
sequenceDiagram
    box rgb(26,26,46) AI Client
        participant User
        participant Agent as AI Agent
    end
    box rgb(15,52,96) MCP Server
        participant MCP as FastMCP Server
        participant Tool as MCP Tool
        participant KB as Knowledge Base
    end

    User->>Agent: "How do I integrate GoPay?"
    Agent->>MCP: tools/call midtrans_get_payment_method_guide<br/>{"payment_method": "gopay"}
    MCP->>Tool: Route to handler
    Tool->>KB: PAYMENT_METHOD_DETAILS["gopay"]
    KB-->>Tool: Complete GoPay guide
    Tool-->>MCP: Formatted response
    MCP-->>Agent: GoPay charge example,<br/>response format, flow
    Agent-->>User: Here's how to integrate GoPay...
```

---

## 3. Payment Integration Flow (What the MCP Teaches)

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'primaryColor': '#1a1a2e', 'primaryTextColor': '#e0e0e0', 'primaryBorderColor': '#6c63ff', 'lineColor': '#00d2ff', 'secondaryColor': '#16213e', 'tertiaryColor': '#0f3460', 'fontSize': '14px'}}}%%
flowchart TB
    subgraph BACKEND["🔒 Your Backend Server"]
        style BACKEND fill:#1a1a2e,stroke:#6c63ff,stroke-width:2px,color:#e0e0e0
        B1["1. Create Transaction<br/>POST /snap/v1/transactions"]
        B2["5. Receive Notification<br/>POST /your-webhook-url"]
        B3["6. Verify Signature<br/>SHA512(order_id + status_code<br/>+ gross_amount + server_key)"]
        B4["7. Update Order Status<br/>in your database"]
    end

    subgraph FRONTEND["🌐 Your Frontend"]
        style FRONTEND fill:#0f3460,stroke:#00d2ff,stroke-width:2px,color:#e0e0e0
        F1["2. Load Snap.js"]
        F2["3. snap.pay(token)"]
        F3["8. Show result to user"]
    end

    subgraph MIDTRANS["💳 Midtrans"]
        style MIDTRANS fill:#16213e,stroke:#ff6b6b,stroke-width:2px,color:#e0e0e0
        M1["Snap Payment Popup"]
        M2["Process Payment"]
        M3["Send Notification"]
    end

    subgraph CUSTOMER["👤 Customer"]
        style CUSTOMER fill:#1a1a2e,stroke:#ffd93d,stroke-width:2px,color:#e0e0e0
        C1["4. Complete Payment<br/>(card, e-wallet, VA, etc.)"]
    end

    B1 -->|"snap_token"| F1
    F1 --> F2
    F2 --> M1
    M1 --> C1
    C1 --> M2
    M2 --> M3
    M3 --> B2
    B2 --> B3
    B3 --> B4
    B4 -.->|"Status update"| F3
```

---

## 4. Knowledge Base Structure

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'primaryColor': '#1a1a2e', 'primaryTextColor': '#e0e0e0', 'primaryBorderColor': '#6c63ff', 'lineColor': '#00d2ff', 'secondaryColor': '#16213e', 'tertiaryColor': '#0f3460', 'fontSize': '14px'}}}%%
mindmap
    root(("📚 MCP Midtrans<br/>Knowledge Base"))
        ("🚀 Getting Started")
            ["Overview & Products"]
            ["Authorization Guide"]
            ["HTTP Request Guide"]
            ["Sandbox Testing"]
        ("💳 Payment Methods")
            ["Credit/Debit Card"]
            ["GoPay / QRIS"]
            ["ShopeePay / OVO"]
            ["BCA/BNI/BRI/Permata/CIMB VA"]
            ["Mandiri Bill"]
            ["Indomaret / Alfamart"]
            ["Akulaku / Kredivo"]
        ("🔌 Integration")
            ["Snap API"]
            ["Core API (Charge)"]
            ["Subscription API"]
            ["Payment Link"]
            ["Invoicing"]
        ("💻 Code Examples")
            ["Python (Flask/FastAPI)"]
            ["Django (Views/DRF)"]
            ["Node.js (Express)"]
            ["Go"]
            ["PHP"]
        ("📋 Reference")
            ["JSON Object Schemas (14)"]
            ["Status Codes"]
            ["Notification Handling"]
            ["Transaction Management"]
```

---

## 5. Docker & uvx Deployment

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'primaryColor': '#1a1a2e', 'primaryTextColor': '#e0e0e0', 'primaryBorderColor': '#6c63ff', 'lineColor': '#00d2ff', 'secondaryColor': '#16213e', 'tertiaryColor': '#0f3460', 'fontSize': '14px'}}}%%
flowchart LR
    subgraph BUILD["📦 Build"]
        style BUILD fill:#1a1a2e,stroke:#6c63ff,stroke-width:2px,color:#e0e0e0
        SRC["Source Code<br/>src/mcp_midtrans/"]
        TOML["pyproject.toml"]
    end

    subgraph DEPLOY_UVX["🐍 uvx"]
        style DEPLOY_UVX fill:#0f3460,stroke:#00d2ff,stroke-width:2px,color:#e0e0e0
        UVX["uvx --from . mcp-midtrans"]
    end

    subgraph DEPLOY_DOCKER["🐳 Docker"]
        style DEPLOY_DOCKER fill:#0f3460,stroke:#00d2ff,stroke-width:2px,color:#e0e0e0
        DOCKER["docker build -t mcp-midtrans ."]
        RUN["docker run -i --rm mcp-midtrans"]
    end

    subgraph CLIENTS["🖥️ Connect"]
        style CLIENTS fill:#16213e,stroke:#ffd93d,stroke-width:2px,color:#e0e0e0
        VS[".vscode/mcp.json"]
        CC["claude_desktop_config.json"]
        CU[".cursor/mcp.json"]
    end

    SRC --> UVX
    TOML --> UVX
    SRC --> DOCKER
    TOML --> DOCKER
    DOCKER --> RUN
    UVX --> VS
    UVX --> CC
    UVX --> CU
    RUN --> VS
    RUN --> CC
    RUN --> CU
```

---

## 6. MCP Tool Coverage Map

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'primaryColor': '#1a1a2e', 'primaryTextColor': '#e0e0e0', 'primaryBorderColor': '#6c63ff', 'lineColor': '#6c63ff', 'secondaryColor': '#16213e', 'tertiaryColor': '#0f3460', 'fontSize': '14px'}}}%%
graph LR
    subgraph NAVIGATION["🧭 Navigation"]
        style NAVIGATION fill:#1a1a2e,stroke:#6c63ff,stroke-width:2px,color:#e0e0e0
        MAP["get_documentation_map"]
        SEARCH["search_documentation"]
    end

    subgraph GUIDES["📖 Guides"]
        style GUIDES fill:#0f3460,stroke:#00d2ff,stroke-width:2px,color:#e0e0e0
        DOC["get_documentation<br/>(15 topics)"]
        PM["get_payment_method_guide<br/>(15 methods)"]
        SNAP["get_snap_integration<br/>(backend + frontend)"]
    end

    subgraph REFERENCE["📋 Reference"]
        style REFERENCE fill:#16213e,stroke:#ff6b6b,stroke-width:2px,color:#e0e0e0
        SCHEMA["get_json_object_schema<br/>(14 types)"]
        STATUS["get_status_codes<br/>(2xx-5xx)"]
    end

    subgraph CODE["💻 Code Generation"]
        style CODE fill:#1a1a2e,stroke:#ffd93d,stroke-width:2px,color:#e0e0e0
        EX["get_code_example<br/>(5 languages)"]
        CHARGE["get_charge_example<br/>(15 methods)"]
        NOTIF["get_notification_handler<br/>(4 languages)"]
    end

    MAP -.->|"discover"| GUIDES
    MAP -.->|"discover"| REFERENCE
    MAP -.->|"discover"| CODE
    SEARCH -.->|"find"| GUIDES
    SEARCH -.->|"find"| REFERENCE
    SEARCH -.->|"find"| CODE
```
