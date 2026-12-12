# Vision-Cascade: AI Network Topology Auditor

An autonomous, multi-modal AI Agent that reads network diagrams, identifies security vulnerabilities, enriches device data via web search, and generates a newly redesigned topology using Graphviz.

## 🚀 Features
- **Vision Extraction:** Uses OpenAI's `gpt-4o` to analyze an image and extract the network topology into structured JSON.
- **Agentic Reasoning:** Uses LangChain to decide if it needs to search the web for specific device specs (via Tavily API).
- **Security Redesign:** The Agent applies industry best practices. If a perimeter firewall is missing, it automatically inserts it into the JSON schema.
- **Graphviz Rendering:** Uses a deterministic Python script and Pydantic validation to render the final JSON into a clean `.png` diagram.

## 🏗️ Architecture Workflow
1. **User** provides a network image.
2. **Agent** calls `analyze_network_diagram` (Vision Tool).
3. **Agent** evaluates the JSON. If unknown devices are found, it calls `web_search` (Tavily Tool).
4. **Agent** modifies the JSON to fix security flaws (e.g., adding a Next-Gen Firewall).
5. **Agent** passes the new JSON to `generate_network_diagram` (Graphviz Tool).
6. **File System** saves the new `.png` diagram.

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/jarrano/Vision-Cascade-Network-Agent.git
   cd Vision-Cascade-Network-Agent