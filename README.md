
# 🤖 AgenticChatbot — Intelligent AI Agent Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-121212?style=for-the-badge&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-00875A?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge)
![Tavily](https://img.shields.io/badge/Tavily-Web_Search-blue?style=for-the-badge)

## 📌 Overview

AgenticChatbot is a modular Agentic AI platform built using LangGraph, LangChain, and Large Language Models (LLMs) to deliver intelligent conversations, dynamic tool execution, real-time information retrieval, and automated AI research workflows.

Unlike traditional chatbots that rely solely on predefined conversational flows, AgenticChatbot leverages graph-based orchestration, shared state, conditional routing, and external tools to dynamically determine execution paths based on user requirements.

The platform provides an interactive Streamlit interface with configurable LLM providers and multiple AI-powered use cases.

---

## ✨ Key Features

### 🧠 Intelligent Conversational AI
- Context-aware conversational responses.
- LLM-powered natural language understanding.
- Message-based state management.
- Configurable model selection.

### 🌐 Real-Time Web Search
- Integration with Tavily Search API.
- Dynamic retrieval of external information.
- Autonomous tool selection through LLM tool calling.
- Incorporation of retrieved information into generated responses.

### 🔄 Agentic Workflow Orchestration
- Graph-based execution using LangGraph.
- Conditional routing between chatbot and tool nodes.
- Shared state across workflow components.
- Iterative tool execution and response generation.
- Modular and extensible graph architecture.

### 📰 Automated AI News Research
- Automated retrieval of AI-related news.
- LLM-powered news summarization.
- Multi-stage research and content generation workflows.
- Markdown-based report generation.
- Local storage of generated news reports.

### 🔌 Multi-LLM Integration
- OpenAI model integration.
- Groq model integration.
- Configurable model selection through the user interface.
- Flexible architecture for integrating additional LLM providers.

### 🎨 Interactive User Interface
- Streamlit-powered web application.
- Sidebar-based configuration.
- Secure API key input fields.
- Multiple AI use case selection.
- Interactive conversational experience.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[LLM and Use Case Configuration]
    C --> D[LangGraph Graph Builder]

    D --> E[Basic Chatbot]
    D --> F[Web Search Agent]
    D --> G[AI News Agent]

    E --> H[LLM Response]

    F --> I{Tool Required?}
    I -->|Yes| J[Tavily Search Tool]
    J --> F
    I -->|No| H

    G --> K[Fetch AI News]
    K --> L[Summarize News]
    L --> M[Generate Markdown Report]

    H --> N[Display Results]
    M --> N
```

---

## ⚙️ Agent Workflows

### 1. Basic Chatbot

A conversational AI workflow that processes user queries and generates responses using the selected LLM.

```mermaid
flowchart LR
    A[START] --> B[Chatbot Node]
    B --> C[END]
```

### 2. Chatbot with Web Search

An intelligent tool-enabled agent that determines whether external information is required before generating a response.

```mermaid
flowchart TD
    A[START] --> B[Chatbot Node]
    B --> C{Tool Call Required?}
    C -->|Yes| D[Tool Node]
    D --> B
    C -->|No| E[END]
```

The agent can execute external search tools, process their results, and generate contextually relevant answers.

### 3. AI News Research Agent

An automated research pipeline that retrieves, summarizes, and stores AI-related news.

```mermaid
flowchart LR
    A[START] --> B[Fetch News]
    B --> C[Summarize News]
    C --> D[Save Report]
    D --> E[END]
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core application development |
| LangGraph | Agent orchestration and stateful workflows |
| LangChain | LLM integration and tool calling |
| OpenAI | Large Language Model provider |
| Groq | LLM inference provider |
| Tavily | Real-time web search |
| Streamlit | Interactive frontend |
| Python-dotenv | Environment configuration |
| Markdown | Automated report generation |
| Git & GitHub | Version control |

---

## 📂 Project Structure

```text
AgenticChatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── AINews/
│   └── Generated news reports
│
└── src/
    └── langgraphagenticai/
        │
        ├── main.py
        │
        ├── graph/
        │   └── graph_builder.py
        │
        ├── nodes/
        │   ├── basic_chatbot_node.py
        │   ├── chatbot_with_tools.py
        │   └── ai_news_node.py
        │
        ├── state/
        │   └── state.py
        │
        ├── tools/
        │   └── search_tool.py
        │
        └── ui/
            └── User interface and configuration
```

### Core Components

| Component | Responsibility |
|-----------|----------------|
| Graph Builder | Constructs and compiles LangGraph workflows |
| State | Maintains shared workflow information |
| Nodes | Encapsulates individual agent operations |
| Tools | Integrates external capabilities |
| UI | Handles user interaction and configuration |
| AI News | Stores generated research reports |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or 3.12 recommended
- Git
- OpenAI or Groq API key
- Tavily API key for web-enabled workflows

### 1. Clone the Repository

```bash
git clone https://github.com/HarshitGarg008/AgenticChatbot.git

cd AgenticChatbot
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate the virtual environment.

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Obtain the required API keys from the respective platforms.

- OpenAI: https://platform.openai.com/api-keys
- Groq: https://console.groq.com/keys
- Tavily: https://app.tavily.com/

Enter the required API keys through the application's configuration interface.

Never commit API keys or other credentials to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

---

## 💡 Example Use Cases

| Use Case | Example Query |
|----------|---------------|
| Conversational AI | Explain the CAP theorem with examples |
| Technical Assistant | Explain how distributed caching works |
| Web Research | Find recent developments in generative AI |
| AI News | Generate a summary of recent AI news |
| Knowledge Discovery | Research emerging agentic AI frameworks |
| Learning Assistant | Explain LangGraph conditional edges |

---

## 🧩 Engineering Concepts Implemented

- Agentic AI architecture
- Large Language Model integration
- Graph-based workflow orchestration
- Conditional edge routing
- Shared state management
- Autonomous tool calling
- External API integration
- Prompt engineering
- Multi-step task execution
- Modular software architecture
- Object-oriented programming
- Separation of concerns
- Automated research and summarization
- Configurable LLM providers

---

## 📈 Scalability and Extensibility

AgenticChatbot follows a modular architecture that separates workflow orchestration, agent logic, external tools, and user interface components.

This architecture provides a foundation for:

- Adding new agents without redesigning existing workflows.
- Integrating additional LLM providers.
- Registering new external tools and APIs.
- Introducing specialized domain-specific workflows.
- Extending state management capabilities.
- Supporting more complex agent coordination patterns.

---

## 🔮 Future Enhancements

- [ ] Retrieval-Augmented Generation (RAG)
- [ ] PDF and document-based question answering
- [ ] FAISS vector database integration
- [ ] Persistent conversational memory
- [ ] Multi-agent collaboration
- [ ] Model Context Protocol (MCP) integration
- [ ] Human-in-the-loop approval workflows
- [ ] Automatic retries and fallback mechanisms
- [ ] LangSmith observability and tracing
- [ ] LLM evaluation and regression testing
- [ ] Hallucination detection and AI guardrails
- [ ] FastAPI-based backend services
- [ ] Docker containerization
- [ ] CI/CD pipeline integration
- [ ] Cloud deployment

---

## 🎯 Project Objectives

The primary objective of AgenticChatbot is to explore how Large Language Models can evolve from simple conversational systems into intelligent, tool-enabled agents capable of executing multi-step workflows.

The project demonstrates the practical implementation of modern Agentic AI engineering concepts, including dynamic decision-making, stateful execution, external tool integration, and automated information processing.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a pull request.

---

## 👨‍💻 Author

**Harshit Garg**

B.Tech — Computer Science and Engineering

Cloud Computing and Virtualization Technology

Interested in Backend Engineering, Agentic AI, Generative AI, Cloud Computing, and Scalable Distributed Systems.

[![GitHub](https://img.shields.io/badge/GitHub-HarshitGarg008-181717?style=for-the-badge&logo=github)](https://github.com/HarshitGarg008)

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a star.

**Built with Python, LangGraph, LangChain, and Generative AI.**
