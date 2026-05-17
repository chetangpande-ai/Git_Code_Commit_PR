# Quick Reference Guide

## Installation

```bash
# Navigate to project
cd d:\AI\Git_Code_Commit_PR

# Create and activate virtual environment
uv venv
uv venv\Scripts\activate  # Windows

# Install dependencies
uv pip install -e .
```

## Configuration

```bash
# Copy template
cp .env.example .env

# Edit .env with your keys
# GROQ_API_KEY=xxx
# GITHUB_TOKEN=xxx
# GITHUB_REPO=owner/repo
```

## Basic Usage

```bash
# Generate code from test file (no commit)
python main.py tests.yaml --no-commit

# Generate code AND create PR
python main.py tests.yaml

# Check setup
python setup.py

# Run with custom test file
python main.py my_custom_tests.json
```

## Test File Format (YAML - Recommended)

```yaml
tests:
  - name: FunctionName
    description: What this function does
    language: python
    framework: pytest
    input:
      param1: value1
    expected:
      result: expected_value
```

## Architecture Overview

```
User provides test scenarios (YAML/JSON)
           ↓
    TestParser reads file
           ↓
    CodeGenAgent orchestrates workflow:
      1. Parse scenarios
      2. Generate code via Groq LLM
      3. Generate pytest tests
      4. Commit to GitHub (if configured)
      5. Create pull request
           ↓
    Results: Generated code + PR link
```

## Key Files

| File | Purpose |
|------|---------|
| `main.py` | Entry point, CLI interface |
| `code_generator_agent.py` | LangGraph agent workflow |
| `test_parser.py` | Parse test scenarios |
| `github_integrator.py` | GitHub operations |
| `.env.example` | Environment template |
| `pyproject.toml` | UV dependencies |

## Common Tasks

### Run with Examples
```bash
python main.py example_tests.yaml --no-commit
```

### Create Custom Tests
1. Create `my_tests.yaml`:
```yaml
tests:
  - name: MyFunction
    description: Does something
    input: {x: 1}
    expected: {result: 2}
```

2. Run:
```bash
python main.py my_tests.yaml
```

### Enable GitHub Integration
1. Get GitHub token: https://github.com/settings/tokens
2. Edit `.env`:
```env
GITHUB_TOKEN=your_token
GITHUB_REPO=owner/repo-name
```

3. Run (without --no-commit):
```bash
python main.py tests.yaml
```

### Debug Agent Workflow
Edit `code_generator_agent.py`:
```python
# Add logging
logger.debug(f"Scenario: {scenario}")

# Or run setup check
python setup.py
```

## Environment Variables

```env
# Required
GROQ_API_KEY=your_api_key

# Optional (for GitHub)
GITHUB_TOKEN=your_token
GITHUB_REPO=owner/repo-name
GITHUB_BASE_BRANCH=main

# Model config
MODEL_NAME=mixtral-8x7b-32768
TEMPERATURE=0.7
MAX_ITERATIONS=10
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| ModuleNotFoundError | Run `uv pip install -e .` |
| GROQ_API_KEY error | Check `.env` file exists and is loaded |
| GitHub auth fails | Verify token has `repo` scope |
| No code generated | Check test file format, try example_tests.yaml |

## Development

### Add new node to agent
Edit `code_generator_agent.py`:
```python
def _my_node(self, state: AgentState) -> AgentState:
    # Your logic here
    return state

# Add to workflow
workflow.add_node("my_node", self._my_node)
workflow.add_edge("previous_node", "my_node")
```

### Customize code generation prompt
Edit `_create_code_generation_prompt()` method in `code_generator_agent.py`.

### Add GitHub operations
Edit `github_integrator.py` and add methods to `GitHubIntegrator` class.

## Performance Tips

- Use `mixtral-8x7b-32768` model (fastest)
- Process smaller batches of scenarios
- Reduce `TEMPERATURE` for more deterministic code
- Use `--no-commit` for testing to avoid rate limiting

## Resources

- LangChain: https://python.langchain.com/
- LangGraph: https://langchain-ai.github.io/langgraph/
- Groq: https://groq.com/
- GitHub API: https://docs.github.com/en/rest
- PyGithub: https://pygithub.readthedocs.io/

---

**For full documentation, see [README.md](README.md)**
