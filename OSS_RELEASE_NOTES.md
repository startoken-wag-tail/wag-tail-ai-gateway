# Wag-Tail AI Gateway OSS Edition - Release Notes

## Version 1.0.0 - Initial OSS Release

### Overview
The Wag-Tail AI Gateway Open Source Edition is a lightweight, extensible AI gateway for LLM applications, derived from the enterprise codebase with a focus on core functionality and simplicity.

### What's Included

#### Core Features
- **FastAPI-based Gateway**: High-performance async web framework
- **Multi-Provider LLM Support**: OpenAI, Azure, Anthropic, Google Gemini, Ollama
- **Plugin Architecture**: Extensible design with 3 core plugins
- **Redis Caching**: Response caching for improved performance
- **YAML Configuration**: Simple file-based configuration management
- **API Key Authentication**: Basic security with API key validation
- **Pattern-based Filtering**: Block dangerous prompts and SQL injection attempts

#### Plugins (3 Core)
1. **wag_tail_key_auth**: API key authentication and validation
2. **wag_tail_basic_guard**: Pattern-based security filtering
3. **wag_tail_llm_routing**: Intelligent LLM provider routing

#### File Structure
```
wag_tail_OSS/
├── main.py                  # Simplified gateway entry point
├── plugin_loader.py         # OSS plugin loading (3 plugins)
├── config/
│   ├── sys_config.yaml      # Basic system configuration
│   ├── llm_routing.yaml     # LLM provider settings
│   └── basic_guard_config.yaml # Security patterns
├── llm_providers/           # LLM integrations
├── startoken-plugins/       # 3 OSS plugins
├── utils/                   # Basic utilities
├── requirements.txt         # Core dependencies only
├── Dockerfile              # Container deployment
├── docker-compose.yml      # Full stack deployment
└── test_oss.py            # OSS functionality tests
```

### What's Removed from Enterprise

#### Enterprise-Only Features
- ❌ License validation system (`license_loader.py`)
- ❌ Admin portal (React frontend + backend APIs)
- ❌ Async processing with Celery workers
- ❌ PostgreSQL database backend
- ❌ AI-based threat classification
- ❌ Semantic vector caching
- ❌ Advanced PII detection with Presidio
- ❌ Group-based rate limiting
- ❌ Priority queue management
- ❌ HashiCorp Vault integration
- ❌ Langfuse observability
- ❌ Webhook guardrails
- ❌ Output filtering
- ❌ Database-backed configuration

#### Enterprise Plugins (9 removed)
- `wag_tail_classifier` - AI threat detection
- `wag_tail_semantic_cache` - Vector similarity cache
- `wag_tail_pii_guard` - Advanced PII detection
- `wag_tail_output_guard` - Response filtering
- `wag_tail_priority_queue` - Request prioritization
- `wag_tail_group_limit` - Organization rate limits
- `wag_tail_vault_plugin` - Secret management
- `wag_tail_langfuse` - Observability platform
- `wag_tail_webhook_guardrail` - External validation

### Dependencies Comparison

#### OSS Dependencies (8 packages)
```
fastapi==0.104.1
uvicorn==0.24.0
pydantic==2.5.0
redis==5.0.1
aiohttp==3.9.1
pyyaml==6.0.1
python-multipart==0.0.6
httpx==0.25.2
```

#### Enterprise Dependencies (removed)
```
celery==5.3.4
psycopg2-binary==2.9.9
presidio-analyzer==2.2.33
chromadb==0.4.22
langfuse==2.0.0
sqlalchemy==2.0.23
transformers==4.36.0
torch==2.1.0
```

### Performance Characteristics

| Metric | OSS Edition | Enterprise Edition |
|--------|------------|-------------------|
| Latency | ~200-500ms | <100ms (with cache) |
| Throughput | ~100 req/s | 1000+ req/s |
| Caching | Key-value only | Semantic + key-value |
| Processing | Sync only | Async with workers |
| Scaling | Vertical | Horizontal |

### API Compatibility

#### Available Endpoints
- `GET /` - Gateway information
- `GET /health` - Health check
- `POST /chat` - Main chat endpoint

#### Removed Endpoints
- `POST /chat/async` - Async processing
- `GET /admin/*` - Admin portal APIs
- `GET /api/monitoring/*` - Metrics APIs
- `POST /api/config/*` - Configuration APIs
- `GET /api/plugins/status` - Plugin monitoring

### Quick Start

```bash
# Using Docker Compose (recommended)
docker-compose up

# Manual installation
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py

# Run tests
python test_oss.py
```

### Migration Path

#### From Enterprise to OSS
1. Export configuration from enterprise
2. Remove enterprise-specific settings
3. Deploy OSS version
4. Test with reduced feature set

#### From OSS to Enterprise
1. Contact Startoken for license
2. Install enterprise dependencies
3. Setup PostgreSQL database
4. Configure additional plugins
5. Enable admin portal

### Known Limitations

1. **Security**: No AI-based threat detection
2. **Performance**: No semantic caching or async processing
3. **Monitoring**: No admin portal or advanced metrics
4. **Configuration**: File-based only, no hot reload
5. **Authentication**: Basic API key only, no groups/organizations

### Support

- **GitHub Issues**: Report bugs and request features
- **Discord Community**: Join discussions
- **Documentation**: See wiki for detailed guides
- **Enterprise Upgrade**: Contact enterprise@startoken.com

### License

Apache License 2.0 - See LICENSE file for details

### Acknowledgments

This OSS edition is derived from the Wag-Tail AI Gateway Enterprise Edition, with features carefully selected for open-source release while maintaining core functionality and security.

---

**Note**: This is the initial OSS release. Future versions may include additional features based on community feedback and contributions.