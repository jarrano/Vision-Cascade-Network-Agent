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


### Why this architecture matters:
- **Tool 2 (Vision) extracts, Tool 3 (Graphviz) renders:** We do not rely on the LLM to write raw Graphviz code on the fly (which often results in syntax errors). Instead, Tool 2 produces a structured JSON Intermediate Representation (IR), and Tool 3 deterministically renders it.
- **Agentic Reasoning (The "alt" block):** The agent evaluates the confidence of the vision extraction. It only triggers Tool 1 (Web Search) if it encounters unknown hardware vendors or missing specifications, saving API costs and tokens.
- **Data Validation:** Before Tool 3 is allowed to render the image, the Agent's JSON is passed through a strict `Pydantic` model to guarantee that the data structure is perfectly valid.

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


### 🧠 Agent's Reasoning & Justification

*Here is the exact output the AI Agent generated explaining its architectural decisions:*

**Changes Made:**
1. **Added a Next-Generation Firewall (NGFW):**
   - **Positioned:** Between the ISP Router and the EdgeRouter to provide an enhanced security boundary.
   - **Functionality:** Offers advanced threat protection features such as IDS/IPS, deep packet inspection, application control, and URL filtering.
2. **Re-Routed Connections:**
   - The network now follows: `ISP Router -> NGFW -> EdgeRouter -> Switch -> Computer`.
   - This structure ensures all incoming and outgoing traffic is inspected and secured by the NGFW before entering the internal network.

**Justification:**
These adjustments align the network with industry-standard security practices, providing better protection against modern threats and attack vectors. By integrating a NGFW, the network benefits from comprehensive security features that prevent unauthorized access and mitigate potential breaches.
