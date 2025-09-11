# Wag-Tail AI Gateway - Open Source Edition v4.4.0

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Version](https://img.shields.io/badge/version-4.4.0-green.svg)](https://github.com/startoken-wag-tail/wag-tail-ai-gateway/releases)

A lightweight, extensible AI Gateway for LLM applications.

## Features

- 🔐 **API Key Authentication** - Simple and secure API key validation
- 🛡️ **Basic Security Filtering** - Pattern-based request filtering
- 🔄 **Multi-Provider LLM Support** - OpenAI, Azure, Anthropic, Google, Ollama
- 💾 **Response Caching** - Redis-based caching for improved performance
- 🔌 **Plugin Architecture** - Extensible design with 3 core plugins
- 📝 **YAML Configuration** - Simple file-based configuration

## Quick Start

### Prerequisites

- Python 3.9+
- Redis server
- API keys for your LLM provider(s)

### Installation

```bash
# Clone the repository
git clone https://github.com/startoken-wag-tail/wag-tail-ai-gateway.git
cd wag-tail-ai-gateway

# Install dependencies
pip install -r requirements.txt

# Configure your settings
cp config/sys_config.yaml.example config/sys_config.yaml
# Edit config/sys_config.yaml with your settings

# Start the gateway
python main.py
```

### Docker Installation

```bash
# Build the image
docker build -t wag-tail-oss .

# Run the container
docker run -d -p 8000:8000 -v ./config:/app/config wag-tail-oss
```

## Configuration

Edit `config/sys_config.yaml`:

```yaml
llm:
  provider: openai
  model: gpt-3.5-turbo
  api_url: https://api.openai.com/v1/chat/completions

redis:
  host: localhost
  port: 6379
  db: 0
```

## Usage

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{
    "messages": [
      {"role": "user", "content": "Hello, world!"}
    ],
    "model": "gpt-3.5-turbo"
  }'
```

## Plugins

The OSS edition includes 3 core plugins:

1. **wag_tail_key_auth** - API key authentication
2. **wag_tail_basic_guard** - Basic security filtering
3. **wag_tail_llm_routing** - LLM provider routing

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## Enterprise Edition

For advanced features including:
- AI-based threat classification
- Semantic caching
- Priority queuing
- Admin portal
- Advanced monitoring

Consider the [Enterprise Edition](https://startoken.com/wag-tail-enterprise).

## Support

- Documentation: [https://docs.wag-tail.io](https://docs.wag-tail.io)
- Issues: [GitHub Issues](https://github.com/startoken-wag-tail/wag-tail-ai-gateway/issues)
- Community: [Discord](https://discord.gg/wag-tail)
