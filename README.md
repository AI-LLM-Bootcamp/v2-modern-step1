# Modern RAG Application - Step 1 (2025 Edition)

A modernized version of the RAG (Retrieval-Augmented Generation) application for querying PDF documents, updated with 2025 best practices and cost-effective models.

## 🆕 What's New in 2025?

- **Python 3.13.3**: Latest stable Python with improved performance
- **Poetry 2.1.4**: Modern dependency management  
- **No LangServe**: Direct FastAPI implementation (LangServe is deprecated)
- **Cost-Effective Models**: 
  - `text-embedding-3-small` (5x cheaper than ada-002)
  - `gpt-4o-mini` (67x cheaper than gpt-4-preview)
- **Cleaner Code**: Simplified structure without deprecated dependencies

## 🚀 Quick Start

### Prerequisites

- Python 3.13.3+
- Poetry 2.1.4+
- PostgreSQL with PGVector extension
- OpenAI API key

### Installation

1. **Clone and navigate to the project:**
   ```bash
   cd v2-modern-step1
   ```

2. **Install dependencies:**
   ```bash
   poetry install
   poetry shell
   ```

3. **Set up environment:**
   ```bash
   cp .env.template .env
   # Edit .env with your API keys
   ```

4. **Set up database:**
   ```bash
   # Create database
   psql -U postgres -c "CREATE DATABASE modern_rag_db;"
   
   # Enable pgvector
   psql -d modern_rag_db -c "CREATE EXTENSION vector;"
   ```

5. **Add PDF documents:**
   - Place your PDF files in the `pdf-documents/` folder

6. **Load and process documents:**
   ```bash
   cd rag-data-loader
   python rag_load_and_process.py
   cd ..
   ```

7. **Run the server:**
   ```bash
   uvicorn app.server:app --reload
   ```

8. **Test the API:**
   - Visit: http://localhost:8000/docs
   - Use the interactive API documentation

## 📊 API Endpoints

- `POST /query` - Query your documents
- `POST /stream` - Streaming responses for real-time interaction
- `GET /health` - Health check
- `GET /docs` - Interactive API documentation

## 💰 Cost Comparison

Compared to the original 2024 version:

- **Embeddings**: 5x cheaper (text-embedding-3-small vs ada-002)
- **LLM**: 67x cheaper (gpt-4o-mini vs gpt-4-1106-preview)
- **Overall**: ~95% cost reduction for typical usage

## 📚 Learning Resources

Check out the accompanying Jupyter notebooks:

1. **nbv2-part1a-setup.ipynb** - Modern setup guide
2. **nbv2-part1b-changes.ipynb** - What changed since 2024
3. **nbv2-part1c-implementation.ipynb** - Step-by-step implementation
4. **nbv2-part1d-comparison.ipynb** - Side-by-side comparison with old version

## 🏗️ Project Structure

```
v2-modern-step1/
├── app/
│   ├── __init__.py
│   ├── server.py          # Modern FastAPI server
│   └── rag_chain.py       # Clean RAG implementation
├── rag-data-loader/
│   └── rag_load_and_process.py  # Document processing
├── pdf-documents/         # Your PDF files
├── tests/
├── pyproject.toml         # Modern dependency management
├── .env.template          # Environment variables template
├── .gitignore
└── README.md
```

## 🔧 Configuration

Edit `.env` with your configuration:

```env
OPENAI_API_KEY=your_openai_api_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com
LANGCHAIN_API_KEY=your_langsmith_api_key_here
LANGCHAIN_PROJECT=ModernRAGStep1-2025
```

## 🛠️ Development

### Adding New Features

The modern structure makes it easy to extend:

- **Custom endpoints**: Add to `app/server.py`
- **New retrievers**: Modify `app/rag_chain.py`
- **Different models**: Update model names in the code

### Running Tests

```bash
poetry run pytest
```

## 📈 Monitoring

If you configured LangSmith (optional), monitor your application at:
- https://smith.langchain.com/

Track:
- Query performance
- Token usage and costs
- Response quality
- Error rates

## 🆚 Comparison with 2024 Version

| Feature | 2024 | 2025 | Improvement |
|---------|------|------|-------------|
| Framework | LangServe (deprecated) | Direct FastAPI | Full control, future-proof |
| Python | 3.11.4 | 3.13.3 | Better performance |
| Embedding | ada-002 ($0.0001/1k) | 3-small ($0.00002/1k) | 5x cheaper |
| LLM | gpt-4-preview | gpt-4o-mini | 67x cheaper |
| Code Complexity | High (TypedDict, itemgetter) | Low (clean patterns) | Better maintainability |

## 🚦 Production Considerations

For production deployment, consider adding:

- Authentication and rate limiting
- Request logging and monitoring
- Connection pooling for database
- Caching for frequently asked questions
- Load balancing for high traffic
- Proper error tracking and alerting

## 🤝 Contributing

This is an educational project. Feel free to:

- Experiment with different models
- Add new features
- Improve error handling
- Optimize performance

## 📄 License

Educational use only. Based on the original LangChain RAG tutorial, modernized for 2025.

## 🙋 Support

For questions about this modernization:

1. Check the Jupyter notebooks for detailed explanations
2. Compare with the original v1-162-part1 implementation
3. Review the cost analysis and feature comparisons

---

🎉 **Happy coding with modern RAG!** This implementation represents current best practices as of September 2025.