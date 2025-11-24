# UrsoAgents

A Python-based agentic architecture for analyzing software licenses using AI. UrsoAgents helps developers understand their software license obligations by providing clear, structured summaries of license terms and requirements.

## Features

- 🔍 Intelligent license search across multiple sources (SPDX, ScanCode)
- 🤖 AI-powered license analysis using Google's ADK
- 📋 Structured license summaries with permissions, limitations, and conditions
- ⚡ Fast and efficient license text retrieval
- 🔄 Multiple fallback sources for comprehensive coverage

## Installation

```bash
# Clone the repository
git clone https://github.com/jsmanrique/UrsoAgents.git
cd UrsoAgents

# Install dependencies
pip install -r requirements.txt
```

## Usage

```python
from agent import legal_analyst_agent

# Initialize the agent
agent = legal_analyst_agent

# Analyze a license by its SPDX identifier
result = agent.run("MIT")

# The result will contain a structured summary of the license
print(result)
```

The output includes:
- Official license name
- Brief abstract
- Permissions (what you can do)
- Limitations (what you cannot do)
- Conditions (what you must do)

## Requirements

- Python 3.x
- Google ADK
- Internet connection for license retrieval

## Architecture

The system consists of three main components:

1. **GoogleSearchLicenseAgent**: Searches for license texts across various sources
2. **LegalAnalystAgent**: Analyzes license text and generates structured summaries
3. **Tools**: Direct integrations with SPDX and ScanCode license databases

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

J. Manrique Lopez de la Fuente <jsmanrique@gmail.com>

---
*Note: This tool is designed to provide informative license summaries but should not be considered legal advice. Always consult with legal professionals for definitive guidance on software licensing matters.*
