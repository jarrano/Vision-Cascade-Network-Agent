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

## 🏗️ System Architecture

The diagram below illustrates the complete execution loop of the agent. It highlights the separation of concerns between the LLM (the reasoning brain) and deterministic Python tools.

![Agent Architecture Workflow](agent_workflow_diagram.png)
<img width="5328" height="3372" alt="vision_cascade_diagram_gpt-4o-mini" src="https://github.com/user-attachments/assets/e220e424-a9ee-4f83-a986-5052c0100a82" />



## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/jarrano/Vision-Cascade-Network-Agent.git
   cd Vision-Cascade-Network-Agent

## 📸 Before & After

**Original Network:**

<img width="759" height="358" alt="network_diagram" src="https://github.com/user-attachments/assets/4bd37530-d54e-45a9-bc68-2b310c099c29" />

**AI Redesigned Network:**

<img width="216" height="531" alt="agent_generated_network" src="https://github.com/user-attachments/assets/673979f9-8d84-41a9-bc7f-1ff8dfd0c680" />
