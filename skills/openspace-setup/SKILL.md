---
name: openspace-setup
description: >
  Install and configure OpenSpace (HKUDS open source AI Agent self-evolution engine).
  Trigger: "install OpenSpace", "setup openspace", "港大 OpenSpace".
---

# OpenSpace Setup Skill

## When to Use
User wants to install and configure OpenSpace from HKUDS.

## Prerequisites
- Python 3.10+ installed
- Git installed (for cloning)
- LLM API key (Zhipu recommended for Chinese)

## Step-by-Step Installation

### 1. Clone or Download
```bash
# If git clone works:
git clone https://github.com/HKUDS/OpenSpace.git [destination]

# If GitHub blocked, download ZIP:
# https://github.com/HKUDS/OpenSpace/archive/refs/heads/main.zip
```

### 2. Install Dependencies
```bash
cd OpenSpace
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
pip install -e . -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 3. Configure .env File
Create `openspace/.env`:
```bash
# LLM Configuration (Zhipu free model)
OPENSPACE_MODEL=openai/glm-4-flash
OPENAI_API_KEY=[your Zhipu API key]
OPENAI_API_BASE=https://open.bigmodel.cn/api/paas/v4

# Optional: OpenSpace community API
OPENSPACE_API_KEY=[from open-space.cloud]

# Optional: GitHub token for MCP
GITHUB_TOKEN=[your GitHub PAT]
```

### 4. Configure MCP Servers
Edit `openspace/config/config_mcp.json`:
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}"
      }
    },
    "fetch": {
      "command": "npx",
      "args": ["-y", "mcp-fetch-server"]
    }
  }
}
```

### 5. Verify Installation
```bash
openspace-mcp --help
openspace -q "你好"  # Test LLM connection
```

## Recommended Configuration

### Grounding Config
```bash
# For Chinese models, use multilingual embedding:
embedding_model: "BAAI/bge-m3"  # instead of bge-small-en-v1.5
```

### GUI Automation (Optional)
```bash
pip install pyautogui Pillow
```

## Troubleshooting

### "Model not recognized" error
- Use `openai/` prefix: `openai/glm-4-flash` instead of `zhipu/glm-4-flash`

### "Rate limit" error
- Check API key quota: https://open.bigmodel.cn/usercenter
- Upgrade to paid plan if needed

### MCP server fails to start
- Check npm: `npx --version`
- Try installing npx if missing

## Key Files
- Config: `openspace/.env`
- MCP: `openspace/config/config_mcp.json`
- Grounding: `openspace/config/config_grounding.json`
- Skills: `openspace/skills/` (community skills)

## Verification Commands
```bash
# Check installation
pip show openspace

# Test LLM
openspace -q "say hi"

# Test MCP
npx -y @modelcontextprotocol/server-github list_repos
```
