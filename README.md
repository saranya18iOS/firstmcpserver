📌 Leave Management MCP Server

A simple Model Context Protocol (MCP) server built using Python and FastMCP to manage employee leave operations such as:

Checking leave balance
Applying for leave
Maintaining leave history (mock data)

This project is designed for learning MCP integration with Claude Desktop and MCP Inspector.

🚀 Features
📊 Get employee leave balance
📝 Apply for leave with date range
📅 Track leave history (in-memory mock DB)
🔌 MCP-ready tool integration for Claude Desktop
🧪 Testable via MCP Inspector

myfirstmcpserver/
│
├── main.py                  # MCP server entry point
├── data.py                 # Mock employee database
├── services/
│   ├── __init__.py
│   └── leave_service.py    # Business logic layer
│
├── pyproject.toml         # Dependencies (uv / MCP)
├── README.md              # Project documentation

⚙️ Installation
1. Clone the repository
git clone https://github.com/saranya18iOS/firstmcpserver.git
cd firstmcpserver
2. Create virtual environment (uv)
uv venv
uv sync
3. Install dependencies

Already handled via:

uv sync

Dependencies:

mcp[cli]
httpx
▶️ Run MCP Server
uv run main.py
🧠 MCP Tools Available
1. Get Leave Balance

Tool name:

employee_leave_balance

Input:

{
  "emp_id": "EMP001"
}

Output:

{
  "emp_id": "EMP001",
  "name": "John Doe",
  "leave_balance": 15,
  "leave_history": []
}
2. Apply Leave

Tool name:

employee_apply_leave

Input:

{
  "emp_id": "EMP001",
  "start_date": "2025-08-01",
  "end_date": "2025-08-03",
  "reason": "Vacation"
}

Output:

{
  "status": "success",
  "message": "Leave applied successfully",
  "remaining_balance": 12
}
🧪 Testing with MCP Inspector

Run:

npx @modelcontextprotocol/inspector uv run main.py

Then open:

http://localhost:6274
🤖 Claude Desktop Integration

Add this to your Claude Desktop config:

{
  "mcpServers": {
    "leave-management": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\Users\\manoharan_s\\myfirstmcpserver",
        "run",
        "main.py"
      ]
    }
  }
}
📌 Example Prompts in Claude
“What is leave balance of EMP001?”
“Apply leave for EMP001 from 2025-08-01 to 2025-08-03 for vacation”
“Show leave history of EMP001”
🧩 Tech Stack
Python 3.12+
MCP (Model Context Protocol)
FastMCP
uv package manager
📈 Future Improvements
SQLite database instead of in-memory data
Leave approval workflow (manager role)
Authentication layer
Audit logs
REST API integration
👨‍💻 Author

Built for learning MCP + Claude Desktop integration.

