"""
Main entry point for the code generation agent.
"""

import os
import sys
import logging
from pathlib import Path
from dotenv import load_dotenv

from code_generator_agent import CodeGenAgent
from test_parser import TestParser

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def load_test_scenarios(test_file: str) -> list:
    """Load test scenarios from file."""
    logger.info(f"Loading test scenarios from: {test_file}")
    
    with open(test_file, 'r') as f:
        content = f.read()
    
    file_ext = Path(test_file).suffix.lower()
    
    if file_ext == '.yaml' or file_ext == '.yml':
        scenarios = TestParser.parse_yaml(content)
    elif file_ext == '.json':
        scenarios = TestParser.parse_json(content)
    else:
        scenarios = TestParser.parse_plain_text(content)
    
    logger.info(f"Loaded {len(scenarios)} scenarios")
    return scenarios


def main():
    """Main entry point."""
    # Load environment variables
    load_dotenv()
    
    # Get API key
    groq_api_key = os.getenv("GROQ_API_KEY")
    if not groq_api_key:
        logger.error("GROQ_API_KEY not set in environment")
        sys.exit(1)
    
    # Check if test file is provided
    if len(sys.argv) < 2:
        logger.error("Usage: python main.py <test_file> [--no-commit]")
        logger.error("Example: python main.py tests.yaml")
        sys.exit(1)
    
    test_file = sys.argv[1]
    execute_commit = "--no-commit" not in sys.argv
    
    if not Path(test_file).exists():
        logger.error(f"Test file not found: {test_file}")
        sys.exit(1)
    
    # Load test scenarios
    scenarios = load_test_scenarios(test_file)
    
    # Initialize agent
    model_name = os.getenv("MODEL_NAME", "mixtral-8x7b-32768")
    agent = CodeGenAgent(groq_api_key, model_name)
    
    # Run agent
    logger.info("=" * 60)
    logger.info("Starting Code Generation Agent")
    logger.info("=" * 60)
    
    result = agent.run(scenarios, execute_commit=execute_commit)
    
    # Print results
    logger.info("=" * 60)
    logger.info("Agent Workflow Complete")
    logger.info("=" * 60)
    
    print("\n📊 RESULTS:\n")
    print(f"Status: {result['status']}")
    
    if result.get('generated_code'):
        print(f"\n✅ Generated {len(result['generated_code'])} code file(s):")
        for file_name in result['generated_code'].keys():
            print(f"   - {file_name}")
    
    if result.get('test_code'):
        print(f"\n✅ Generated {len(result['test_code'])} test file(s):")
        for file_name in result['test_code'].keys():
            print(f"   - {file_name}")
    
    if result.get('github_result') and result['github_result'].get('pr_url'):
        print(f"\n✅ Pull Request Created:")
        print(f"   URL: {result['github_result']['pr_url']}")
        print(f"   Branch: {result['github_result']['branch_name']}")
    
    if result.get('error'):
        print(f"\n❌ Error: {result['error']}")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("✨ Agent execution successful!")
    print("=" * 60)


if __name__ == "__main__":
    main()
