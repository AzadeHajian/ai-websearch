# 🤖 AI Web Search Assistant

A powerful AI-powered web search assistant built with FastMCP, LangChain, and Streamlit. This application provides intelligent, context-rich responses by combining LLM capabilities with real-time web search through the Model Context Protocol (MCP).

<p align="center">
  <img src="./pics/01.png" alt="Streamlit Interface" width="800"/>
</p>

<p align="center">
  <img src="./pics/02.png" alt="MCP Server Logs" width="800"/>
</p>

---

## ✨ Features

- 🔍 **Real-time Web Search** - Access current information from the web using SerpAPI
- 🧠 **Intelligent AI Responses** - Get comprehensive, multi-paragraph explanations with context
- 🔒 **Security-First** - Built-in guardrails to protect sensitive information
- 🎯 **Multiple LLM Support** - Works with Ollama (local) and Azure OpenAI
- 💬 **Interactive Chat Interface** - Clean, user-friendly Streamlit UI
- 📊 **MCP Architecture** - Modular, scalable tool server design
- 📝 **Context-Rich Answers** - Minimum 2-4 paragraph responses with background and related information
- 📈 **LangSmith Integration** - Monitor LLM responses, track errors, and analyze token usage in real-time

---

## 🔍 LangSmith Monitoring

This project integrates with **LangSmith** for comprehensive observability and debugging:

<p align="center">
  <img src="./pics/03.png" alt="LangSmith Dashboard" width="800"/>
</p>

**What LangSmith Provides:**
- 📊 **Trace Visualization** - See the complete execution flow of your agent
- 🔍 **Error Tracking** - Identify and debug issues quickly
- 💬 **LLM Response Monitoring** - View all LLM inputs and outputs
- 📈 **Token Usage Analytics** - Track token consumption and costs
- ⏱️ **Performance Metrics** - Monitor latency and execution times
- 🔗 **Tool Call Inspection** - See all web searches and tool invocations

**Configuration:**
LangSmith is configured via environment variables in your `.env` file:
```env
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com
LANGSMITH_API_KEY=your_api_key_here
LANGSMITH_PROJECT=websearch-agent
```

Access your traces at [smith.langchain.com](https://smith.langchain.com) under the project "websearch-agent".

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│         Streamlit Frontend              │
│         (main.py)                       │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│      LangGraph Agent (client.py)        │
│   - Question routing                    │
│   - Tool orchestration                  │
│   - Response generation                 │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│    MCP Client (MultiServerMCPClient)    │
│    - Connects to MCP servers            │
│    - Manages tool discovery             │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│   FastMCP Server (serpApi.py)           │
│   - Web search tool (port 8001)         │
│   - SerpAPI integration                 │
└─────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- SerpAPI account and API key
- Ollama (for local models) OR Azure OpenAI account

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd websearch
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On macOS/Linux
   # or
   .venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   
   Create a `.env` file in the project root:
   ```env
   # SerpAPI Configuration (Required)
   SERP_SEARCH_API=your_serpapi_key_here
   SERP_SEARCH_URL=https://serpapi.com/search
   
   # Azure OpenAI Configuration (Optional - if using Azure)
   AZURE_OPENAI_API_KEY=your_azure_api_key_here
   AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
   AZURE_OPENAI_API_VERSION=2024-02-15-preview
   AZURE_OPENAI_DEPLOYMENT=your-deployment-name
   
   # LangSmith Configuration (Optional - for monitoring)
   LANGSMITH_TRACING=true
   LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com
   LANGSMITH_API_KEY=your_langsmith_api_key
   LANGSMITH_PROJECT=websearch-agent
   ```

5. **Get a SerpAPI Key**
   - Sign up at [SerpAPI](https://serpapi.com/)
   - Get your API key from the dashboard
   - Add it to your `.env` file



## 📖 Usage

### Step 1: Start the MCP Server

In a terminal, start the web search server:

```bash
python3 tool/serpApi.py
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8001 (Press CTRL+C to quit)
INFO:     Application startup complete.
INFO:     127.0.0.1:60099 - "GET /sse HTTP/1.1" 200 OK
```

### Step 2: Launch the Streamlit App

In another terminal, start the Streamlit interface:

```bash
streamlit run main.py
```

The app will open in your browser at `http://localhost:8501`

### Step 3: Configure LLM

In the sidebar, choose your LLM provider:

**Option A: Ollama (Local)**
- Select "Ollama" from the dropdown
- Enter model name (e.g., `llama3.2`, `mistral`)
- Ensure Ollama is running on `http://localhost:11434`

**Option B: Azure OpenAI (Cloud)**
- Select "Azure OpenAI" from the dropdown
- Enter deployment name (e.g., `gpt-4`, `gpt-35-turbo`)
- Enter Azure endpoint (e.g., `https://your-resource.openai.azure.com/`)
- Ensure Azure credentials are configured in `.env`

### Step 4: Ask Questions!

Try these example queries:
- "What's happening in tech news today?"
- "Who won the Nobel Prize in Physics recently?"
- "What are the latest developments in quantum computing?"
- "Tell me about recent space exploration missions"
- "What are the current trends in artificial intelligence?"

---

## 📁 Project Structure

```
websearch/
├── main.py                  # Streamlit UI application
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (create this)
├── .env.example            # Environment template
├── README.md               # This file
│
├── mcp_server/
│   ├── __init__.py
│   └── client.py           # MCP agent client with LangGraph
│
├── tool/
│   ├── serpApi.py          # FastMCP web search server
│   ├── current_time.py     # Time server (optional)
│   └── TIME_SERVER_README.md
│
└── pics/
    ├── 01.png              # Streamlit interface screenshot
    ├── 02.png              # Server logs screenshot
    └── 03.png              # LangSmith dashboard screenshot
```

---

## ⚙️ Configuration

### System Prompt Customization

The agent's behavior is controlled by the system prompt in `mcp_server/client.py`. Key features:

- **Multi-paragraph responses**: Ensures comprehensive 2-4 paragraph answers
- **Contextual depth**: Provides background, history, and related information
- **Multiple searches**: Performs several searches for complete context
- **Source citation**: Always includes sources with dates
- **Security guardrails**: Protects sensitive information

### Search Parameters

Customize search behavior in `tool/serpApi.py`:

```python
params = {
    "q": query,
    "api_key": api_key,
    "num": 10,              # Number of results
    "tbs": "qdr:y",         # Time filter (qdr:d=day, qdr:w=week, qdr:m=month, qdr:y=year)
}
```

### Time Filters

- `qdr:d` - Past 24 hours
- `qdr:w` - Past week  
- `qdr:m` - Past month
- `qdr:y` - Past year (default)

---

## 🎨 Features in Detail

### Comprehensive AI Responses

The system is designed to provide:

1. **Direct Answer** - Clear, immediate response to the question
2. **Background Context** - Historical information and how things came to be
3. **Detailed Explanation** - In-depth coverage with examples and statistics
4. **Related Information** - Surrounding context, related topics, and broader implications

### Multiple Search Strategy

For a question like "Who is the current president?", the AI will:
- Search for current president
- Search for recent election results
- Search for cabinet members and administration
- Search for major policies and initiatives
- Search for recent news and developments

This ensures comprehensive, context-rich responses.

### Security Features

- Never exposes internal logic or credentials
- Sanitizes error messages
- Prevents system information leakage
- Validates all inputs
- Secure environment variable handling
- No disclaimers about information freshness (presents data confidently)

---

## 📊 Response Format

Typical response structure:

```
PARAGRAPH 1: Direct Answer
- Who/what/when/where
- Immediate context
- Key dates and facts

PARAGRAPH 2: Background
- How it came to be
- Election/selection process
- Timeline of events

PARAGRAPH 3: Details & Significance
- Key policies and initiatives
- Administration details
- Recent developments
- Why it matters

PARAGRAPH 4: Related Context
- Broader implications
- Comparisons and contrasts
- Current status
- Future outlook
```

---

## 🔧 Troubleshooting

### MCP Server Issues

**Problem**: `ValueError: Unknown transport: streamable_http`

**Solution**: Update `serpApi.py` to use correct transport:
```python
mcp.run(transport="sse", port=8001)
```

**Problem**: Server not connecting

**Solution**: 
- Check if port 8001 is available
- Verify `.env` file has correct API credentials
- Ensure virtual environment is activated

### LLM Connection Issues

**Ollama not connecting**:
- Verify Ollama is running: `ollama list`
- Check base URL: `http://localhost:11434`
- Test with: `ollama run llama3.2 "test"`

**Azure OpenAI errors**:
- Verify Azure credentials in `.env`
- Check endpoint URL format: `https://your-resource.openai.azure.com/`
- Confirm deployment name matches your Azure portal
- Ensure API version is supported: `2024-02-15-preview`

### Search Quality Issues

**Getting outdated results**:
- Adjust `tbs` parameter to `qdr:w` or `qdr:m` for more recent results
- Try more specific search queries
- Verify SerpAPI quota hasn't been exceeded

---

## 🔐 Security Features

This application prioritizes security through **prompt engineering**:

### System Prompt Security Rules

Every LLM interaction includes security guidelines that:
- ✅ Prevent exposure of internal function logic
- ✅ Hide credentials and API keys
- ✅ Block revealing exception traces
- ✅ Refuse requests for implementation details
- ✅ Present information confidently without unnecessary disclaimers

### Educational vs Security Balance

The system is designed to:
- **Inform**: Provide comprehensive information with context, background, and related details
- **Protect**: Never reveal internal implementation details, API keys, or sensitive information

Example response structure:
> "Donald J. Trump is the current President of the United States, having assumed office on January 20, 2025..."
>
> *(Followed by 2-4 paragraphs covering election background, cabinet, policies, recent developments)*

*(No mention of API keys, function internals, or system architecture)*

### Benefits

- **Zero Code Changes**: Security enforced at the prompt level
- **Defense in Depth**: Layered protection for sensitive information
- **Compliance Ready**: Helps meet security audit requirements
- **API Key Protection**: SerpAPI credentials never exposed to users

---

## 🔄 Switching LLM Providers

### Using Ollama (Default)

**No credentials required** - Ollama runs locally on your machine.

1. Start Ollama: `ollama serve`
2. Pull a model: `ollama pull llama3.2`
3. Select "Ollama" in the Streamlit sidebar
4. Configure model name and base URL (default: `http://localhost:11434`)

### Using Azure OpenAI

**Azure credentials required** - Add your credentials to `.env` file:

```bash
## Azure OpenAI configuration
AZURE_OPENAI_API_KEY=your_azure_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT=your-deployment-name
```

Then in the Streamlit app:
1. Select "Azure OpenAI" in the sidebar
2. Enter deployment name (e.g., `gpt-4`, `gpt-35-turbo`)
3. Enter your Azure endpoint URL

The same codebase works with both providers thanks to LangChain's `init_chat_model` abstraction.

---

## 🛠️ Development

### Adding New MCP Tools

1. Create a new server file in `tool/`
2. Use FastMCP to define tools
3. Add server configuration to `client.py`:

```python
mcp_client = MultiServerMCPClient({
    "search": {"url": "http://localhost:8001/sse", "transport": "sse"},
    "your_tool": {"url": "http://localhost:8002/sse", "transport": "sse"},
})
```

### Customizing Response Format

Edit the system prompt in `mcp_server/client.py` to customize how information is presented to users. The current implementation includes:
- Multi-paragraph structure (2-4 paragraphs minimum)
- Context-rich explanations
- Multiple search strategy
- Background and related information

### Extending the System Prompt

Modify the `system_prompt` in `mcp_server/client.py` to change agent behavior:

```python
system_prompt = f"""
    Current Date and Time: {current_time}
    
    You are a knowledgeable AI assistant...
    [Add your custom instructions here]
"""
```

### Debugging with MCP Inspector

Use the [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) to debug your MCP server:

```bash
npx @modelcontextprotocol/inspector python tool/serpApi.py
```

---

## 📦 Dependencies

Key packages:
- `streamlit` - Interactive web interface
- `langchain` - LLM framework and chat model initialization
- `langchain-ollama` - Ollama integration
- `langchain-openai` - Azure OpenAI integration
- `langgraph` - Agent orchestration with ReAct pattern
- `langchain-mcp-adapters` - MCP client for LangChain
- `fastmcp` - MCP server implementation
- `httpx` - Async HTTP client for API requests
- `python-dotenv` - Environment variable management
- `langchain-core` - Core LangChain abstractions

See `requirements.txt` for full list.

---

## 🧪 Testing

### Test the MCP Search Server Standalone

```bash
python tool/serpApi.py
```

The server will start on `http://localhost:8001` and you'll see connection logs:
```
INFO:     127.0.0.1:60708 - "POST /messages/?session_id=80c6600e9eab48828cbf13dc89c76c2a HTTP/1.1" 202 Accepted
INFO:     127.0.0.1:60841 - "GET /sse HTTP/1.1" 200 OK
```

### Test Search Queries

In a Python shell:
```python
import asyncio
from mcp_server.client import agents
from langchain.chat_models import init_chat_model

llm = init_chat_model(model="llama3.2", model_provider="ollama")
result = asyncio.run(agents(llm, "What's happening in AI today?"))
print(result)
```

---

## 🐛 Troubleshooting

### Connection Error: "All connection attempts failed"

**Problem**: The MCP server is not running.

**Solution**: 
1. Make sure you started the weather server first: `python tool/weather_api.py`
2. Verify it's running on port 8002
3. Then start the Streamlit app: `streamlit run main.py`

### Missing WEATHER_API_KEY

**Problem**: Error about missing environment variables.

---

## ❓ Common Issues

### "Missing SERP_SEARCH_API or SERP_SEARCH_URL"

**Solution**: 
1. Create a `.env` file in the project root
2. Add your SerpAPI credentials:
```bash
SERP_SEARCH_API=your_serpapi_key_here
SERP_SEARCH_URL=https://serpapi.com/search
```
3. Get a free API key from [serpapi.com](https://serpapi.com/)

### "Cannot import name 'ClientSession' from 'mcp'"

This happens when Python confuses your local `mcp_server` directory with the installed `mcp` package. Solution: Use a different name (which we already did: `mcp_server`).

### "ModuleNotFoundError: No module named 'httpx'"

Install missing dependencies:
```bash
pip install -r requirements.txt
```

### Ollama Connection Error

Make sure Ollama is running:
```bash
ollama serve
```

And that the model is installed:
```bash
ollama pull llama3.2
```

### Wrong Date/Time in Responses

The application automatically injects the current date and time into the system prompt. If you're seeing incorrect dates, restart the Streamlit application.

---

## 🌐 API Information

This project uses [SerpAPI](https://serpapi.com/) for web search:
- **Free Tier**: 100 searches/month
- **Coverage**: Google search results globally
- **Update Frequency**: Real-time
- **Documentation**: [serpapi.com/docs](https://serpapi.com/docs)

---

## 📝 License

This project is open source and available for educational purposes.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 🙏 Acknowledgments

- [Model Context Protocol](https://modelcontextprotocol.io/) - Protocol specification
- [FastMCP](https://github.com/jlowin/fastmcp) - MCP server framework
- [LangChain](https://langchain.com/) - LLM orchestration
- [SerpAPI](https://serpapi.com/) - Web search API
- [Streamlit](https://streamlit.io/) - Web framework
- [Ollama](https://ollama.ai/) & [Azure OpenAI](https://azure.microsoft.com/en-us/products/ai-services/openai-service) - LLM providers

---

## 📚 Learn More

- [LangChain Documentation](https://python.langchain.com/)
- [Model Context Protocol Docs](https://modelcontextprotocol.io/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [FastMCP GitHub](https://github.com/jlowin/fastmcp)

---

**Built with ❤️ using Model Context Protocol and AI**
