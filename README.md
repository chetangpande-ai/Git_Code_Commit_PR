# 🤖 Code Generation Agent with GitHub Integration

An AI agent powered by **LangChain**, **LangGraph**, and **Groq** that automatically generates code and tests from test scenarios, then commits them to GitHub with pull requests.

## Features

✨ **Core Capabilities:**
- 📝 Parse test scenarios from YAML, JSON, or plain text
- 🔮 Generate production-ready Python code using AI
- ✅ Generate comprehensive pytest test suites
- 🚀 Automatically commit to GitHub
- 🔄 Create pull requests with detailed descriptions
- 🛡️ Built-in error handling and logging

## Architecture

The agent uses a LangGraph workflow with these stages:

```
Parse Tests → Generate Code → Generate Tests → Commit to GitHub → PR Created
```

### Components

1. **TestParser** (`test_parser.py`)
   - Parse test scenarios from multiple formats
   - Extract requirements and specifications

2. **CodeGenAgent** (`code_generator_agent.py`)
   - LangGraph-based workflow orchestration
   - Uses Groq LLM for code generation
   - Manages agent state and message flow

3. **GitHubIntegrator** (`github_integrator.py`)
   - Clone and manage repositories
   - Create branches and commits
   - Create pull requests

## Installation

### Prerequisites
- Python 3.10+
- UV package manager
- Groq API key ([get one](https://console.groq.com/))
- GitHub API token ([create one](https://github.com/settings/tokens))

### Setup

1. **Clone/Setup Project:**
```bash
cd d:\AI\Git_Code_Commit_PR
```

2. **Install with UV:**
```bash
uv venv
uv venv\Scripts\activate  # On Windows
# or
source uv venv/bin/activate  # On Unix

uv pip install -e .
```

3. **Configure Environment:**
```bash
cp .env.example .env
```

Edit `.env` and add your credentials:
```env
GROQ_API_KEY=your_groq_api_key
GITHUB_TOKEN=your_github_token
GITHUB_REPO=username/repo-name
GITHUB_BASE_BRANCH=main
MODEL_NAME=mixtral-8x7b-32768
TEMPERATURE=0.7
```

## Quick Start

### 1. Define Test Scenarios

Create a `tests.yaml` file:

```yaml
tests:
  - name: Calculate Discount
    description: Create a discount calculator function
    language: python
    framework: pytest
    input:
      original_price: 100
      discount_percent: 20
      tax_percent: 10
    expected:
      final_price: 88.0
      discount_amount: 20
      tax_amount: 8

  - name: Email Validator
    description: Validate email format
    input:
      email: test@example.com
    expected:
      is_valid: true
```

### 2. Run the Agent

```bash
# Generate code and create PR
python main.py tests.yaml

# Or just generate code without committing
python main.py tests.yaml --no-commit
```

### 3. Review Generated Code

The agent will:
1. ✅ Generate Python implementation files
2. ✅ Generate pytest test files
3. ✅ Create a GitHub branch
4. ✅ Commit all files
5. ✅ Create a pull request
6. ✅ Print the PR URL

## Example Test Formats

### YAML Format (Recommended)
```yaml
tests:
  - name: Function Name
    description: What the function should do
    language: python
    framework: pytest
    input:
      param1: value1
      param2: value2
    expected:
      output1: expected_value1
      output2: expected_value2
```

### JSON Format
```json
{
  "tests": [
    {
      "name": "Function Name",
      "description": "Description",
      "input": {"param": "value"},
      "expected": {"result": "value"}
    }
  ]
}
```

### Plain Text Format
```
TEST: Function Name
DESCRIPTION: What this function does
INPUT:
  param1: value1
  param2: value2
EXPECTED:
  result: expected_value
```

## Usage Examples

### Example 1: Authentication Function
```bash
python main.py example_tests.yaml
```

This generates:
- `user_authentication.py` - Auth implementation
- `test_user_authentication.py` - Test suite
- PR created automatically

### Example 2: View Generated Code Without Commit
```bash
python main.py tests.yaml --no-commit
```

Generated files appear in `./generated/` directory.

### Example 3: Custom Test File
Create your own `my_tests.yaml`:
```yaml
tests:
  - name: Calculate Age
    description: Calculate age from birth year
    input:
      current_year: 2026
      birth_year: 1990
    expected:
      age: 36
```

Run it:
```bash
python main.py my_tests.yaml
```

## Advanced Configuration

### Environment Variables
```env
# Required
GROQ_API_KEY=your_key
GITHUB_TOKEN=your_token
GITHUB_REPO=owner/repo

# Optional
MODEL_NAME=mixtral-8x7b-32768     # Groq model
TEMPERATURE=0.7                    # LLM temperature (0-1)
GITHUB_BASE_BRANCH=main           # Target branch
MAX_ITERATIONS=10                 # Max agent iterations
```

### Available Groq Models
- `mixtral-8x7b-32768` (recommended, fast)
- `llama2-70b-4096`
- `gemma-7b-it`

## Workflow Customization

### Modify Agent Behavior

Edit `code_generator_agent.py`:

```python
# Change the system prompt
SystemMessage(content="You are a Python developer specialized in...")

# Add new nodes
workflow.add_node("custom_node", self._custom_node)

# Add validation
workflow.add_node("validate_code", self._validate_code_node)
```

### Extend GitHub Integration

Edit `github_integrator.py`:

```python
# Add additional GitHub operations
def add_labels(self, pr_number, labels):
    pr = self.repo.get_pull(pr_number)
    pr.add_to_labels(*labels)

# Add reviewer assignment
def request_reviewers(self, pr_number, reviewers):
    pr = self.repo.get_pull(pr_number)
    pr.create_review_request(reviewers)
```

## Testing

Run tests:
```bash
uv pip install pytest pytest-asyncio
pytest tests/
```

## Troubleshooting

### "GROQ_API_KEY not set"
```bash
# Make sure .env file exists and is loaded
cp .env.example .env
# Edit .env with your key
```

### "GitHub authentication failed"
```bash
# Verify token has repo scope
# https://github.com/settings/tokens
# Recreate token if needed
```

### "Failed to clone repo"
```bash
# Check GitHub token permissions
# Ensure repo is accessible
# Try: git clone https://github.com/owner/repo.git
```

### "LLM not generating good code"
```python
# Adjust temperature in .env (lower = more deterministic)
TEMPERATURE=0.3

# Or modify the prompt in code_generator_agent.py
# Make it more specific to your domain
```

## Performance Tips

1. **Use faster models**: `mixtral-8x7b-32768` is fastest
2. **Batch test scenarios**: Process multiple scenarios in one run
3. **Caching**: Git-based caching for repeated scenarios
4. **Parallel**: Current design processes sequentially; modify for parallel if needed

## Architecture Diagram

```
┌─────────────────────────────────────────┐
│        Test Scenarios (YAML/JSON)       │
└────────────────┬────────────────────────┘
                 │
         ┌───────▼────────┐
         │  TestParser    │
         │  - Parse YAML  │
         │  - Parse JSON  │
         │  - Parse Text  │
         └───────┬────────┘
                 │
         ┌───────▼──────────────────┐
         │   CodeGenAgent Workflow  │
         ├──────────────────────────┤
         │ 1. Parse Tests Node      │
         │ 2. Generate Code Node    │
         │ 3. Generate Tests Node   │
         │ 4. Commit to GitHub Node │
         └───────┬──────────────────┘
                 │
         ┌───────▼────────────────┐
         │ GitHubIntegrator       │
         │ - Clone Repo           │
         │ - Create Branch        │
         │ - Commit Files         │
         │ - Create PR            │
         └───────┬────────────────┘
                 │
         ┌───────▼──────────┐
         │  Pull Request    │
         │  Created ✓       │
         └──────────────────┘
```

## API Reference

### CodeGenAgent

```python
from code_generator_agent import CodeGenAgent
from test_parser import TestParser

# Initialize agent
agent = CodeGenAgent(groq_api_key="your-key", model_name="mixtral-8x7b-32768")

# Parse scenarios
scenarios = TestParser.parse_yaml(yaml_content)

# Run agent
result = agent.run(scenarios, execute_commit=True)

# Access results
print(result['generated_code'])  # dict of {filename: code}
print(result['test_code'])       # dict of {filename: tests}
print(result['github_result'])   # PR info
```

### GitHubIntegrator

```python
from github_integrator import GitHubIntegrator

# Initialize
integrator = GitHubIntegrator(
    token="your-token",
    repo_name="owner/repo",
    base_branch="main"
)

# One-step workflow
result = integrator.commit_and_create_pr(
    local_path="./repo",
    files={"main.py": "code"},
    branch_name="feature-branch",
    commit_message="Add feature",
    pr_title="Add New Feature",
    pr_description="Description"
)
```

## Contributing

Want to enhance the agent?

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Create a PR

## License

MIT License - see LICENSE file for details

## Support

Issues or questions? Create an issue on GitHub or check the documentation above.

## Next Steps

- ✅ Set up environment with UV
- ✅ Configure API keys
- ✅ Run first test with `python main.py example_tests.yaml`
- ✅ Review generated code and PR
- ✅ Customize for your use case
- ✅ Deploy to production

---

**Happy coding! 🚀**
