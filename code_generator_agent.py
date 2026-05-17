"""
Code generation agent using LangChain and LangGraph.
Generates code from test scenarios and commits to GitHub.
"""

import os
import json
from datetime import datetime
from typing import TypedDict
import logging

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages

from test_parser import TestParser, TestScenario
from github_integrator import GitHubIntegrator

logger = logging.getLogger(__name__)


# Define agent state
class AgentState(TypedDict):
    """State object for the agent workflow."""
    test_scenarios: list[TestScenario]
    generated_code: dict[str, str]  # {file_path: code}
    test_code: dict[str, str]  # {file_path: test_code}
    messages: list
    github_result: dict
    branch_name: str
    error: str


class CodeGenAgent:
    """AI agent for generating code from test scenarios."""
    
    def __init__(self, groq_api_key: str, model_name: str = "mixtral-8x7b-32768"):
        """
        Initialize the code generation agent.
        
        Args:
            groq_api_key: Groq API key
            model_name: Model name to use with Groq
        """
        self.llm = ChatGroq(
            api_key=groq_api_key,
            model=model_name,
            temperature=0.7
        )
        self.workflow = self._create_workflow()
        logger.info(f"Initialized CodeGenAgent with model: {model_name}")
    
    def _create_workflow(self):
        """Create the LangGraph workflow."""
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("parse_tests", self._parse_tests_node)
        workflow.add_node("generate_code", self._generate_code_node)
        workflow.add_node("generate_tests", self._generate_tests_node)
        workflow.add_node("commit_to_github", self._commit_to_github_node)
        workflow.add_node("error_handler", self._error_handler_node)
        
        # Add edges
        workflow.add_edge("parse_tests", "generate_code")
        workflow.add_edge("generate_code", "generate_tests")
        workflow.add_edge("generate_tests", "commit_to_github")
        workflow.add_edge("commit_to_github", END)
        
        # Set entry point
        workflow.set_entry_point("parse_tests")
        
        return workflow.compile()
    
    def _parse_tests_node(self, state: AgentState) -> AgentState:
        """Parse test scenarios."""
        logger.info("Parsing test scenarios...")
        
        # Test scenarios are already parsed before calling the agent
        # This node just validates them
        if not state["test_scenarios"]:
            state["error"] = "No test scenarios provided"
            return state
        
        logger.info(f"Parsed {len(state['test_scenarios'])} scenarios")
        return state
    
    def _generate_code_node(self, state: AgentState) -> AgentState:
        """Generate code from test scenarios."""
        logger.info("Generating code from test scenarios...")
        
        generated_code = {}
        
        for scenario in state["test_scenarios"]:
            try:
                # Create prompt for code generation
                prompt = self._create_code_generation_prompt(scenario)
                
                # Generate code using LLM
                messages = [
                    SystemMessage(content="You are an expert Python developer. Generate clean, well-structured, production-ready code based on the test requirements provided."),
                    HumanMessage(content=prompt)
                ]
                
                response = self.llm.invoke(messages)
                code = response.content
                
                # Extract code from response if it contains markdown
                code = self._extract_code_from_response(code)
                
                # Store generated code
                file_name = f"{scenario.name.lower().replace(' ', '_')}.py"
                generated_code[file_name] = code
                
                logger.info(f"Generated code for: {scenario.name}")
                
            except Exception as e:
                logger.error(f"Failed to generate code for {scenario.name}: {e}")
                state["error"] = str(e)
                return state
        
        state["generated_code"] = generated_code
        return state
    
    def _generate_tests_node(self, state: AgentState) -> AgentState:
        """Generate test code for the generated functions."""
        logger.info("Generating test code...")
        
        test_code = {}
        
        for scenario in state["test_scenarios"]:
            try:
                # Create prompt for test generation
                prompt = self._create_test_generation_prompt(scenario)
                
                # Generate test code using LLM
                messages = [
                    SystemMessage(content="You are an expert Python test developer. Generate comprehensive pytest test code based on the requirements. Use pytest best practices."),
                    HumanMessage(content=prompt)
                ]
                
                response = self.llm.invoke(messages)
                test = response.content
                
                # Extract code from response
                test = self._extract_code_from_response(test)
                
                # Store test code
                file_name = f"test_{scenario.name.lower().replace(' ', '_')}.py"
                test_code[file_name] = test
                
                logger.info(f"Generated tests for: {scenario.name}")
                
            except Exception as e:
                logger.error(f"Failed to generate tests for {scenario.name}: {e}")
                state["error"] = str(e)
                return state
        
        state["test_code"] = test_code
        return state
    
    def _commit_to_github_node(self, state: AgentState) -> AgentState:
        """Commit generated code to GitHub."""
        logger.info("Committing to GitHub...")
        
        try:
            github_token = os.getenv("GITHUB_TOKEN")
            github_repo = os.getenv("GITHUB_REPO")
            base_branch = os.getenv("GITHUB_BASE_BRANCH", "main")
            
            if not github_token or not github_repo:
                logger.warning("GitHub credentials not configured, skipping commit")
                state["github_result"] = {"status": "skipped", "reason": "No GitHub credentials"}
                return state
            
            integrator = GitHubIntegrator(github_token, github_repo, base_branch)
            
            # Clone repo
            repo_path = "./temp_repo"
            integrator.clone_repo(repo_path)
            
            # Prepare all files
            all_files = {**state["generated_code"], **state["test_code"]}
            
            # Create branch name
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            branch_name = f"code-gen-{timestamp}"
            
            # Commit and create PR
            result = integrator.commit_and_create_pr(
                local_path=repo_path,
                files=all_files,
                branch_name=branch_name,
                commit_message=f"Auto-generated code from test scenarios - {timestamp}",
                pr_title=f"Auto-generated Code - {datetime.now().strftime('%Y-%m-%d %H:%M')}",
                pr_description=self._create_pr_description(state["test_scenarios"])
            )
            
            state["github_result"] = result
            state["branch_name"] = branch_name
            
        except Exception as e:
            logger.error(f"Failed to commit to GitHub: {e}")
            state["error"] = str(e)
            state["github_result"] = {"status": "failed", "error": str(e)}
        
        return state
    
    def _error_handler_node(self, state: AgentState) -> AgentState:
        """Handle errors in the workflow."""
        if state.get("error"):
            logger.error(f"Workflow error: {state['error']}")
        return state
    
    @staticmethod
    def _create_code_generation_prompt(scenario: TestScenario) -> str:
        """Create a prompt for code generation."""
        return f"""
Based on the following test scenario, generate clean Python code that implements the required functionality.

Test Name: {scenario.name}
Description: {scenario.description}

Input Requirements:
{json.dumps(scenario.input_data, indent=2)}

Expected Output:
{json.dumps(scenario.expected_output, indent=2)}

Requirements:
1. Generate a complete, production-ready Python module
2. Include comprehensive docstrings
3. Follow PEP 8 style guidelines
4. Include type hints
5. Include error handling
6. Be defensive and validate inputs

Generate the Python code now. Wrap it in ```python and ``` markers.
"""
    
    @staticmethod
    def _create_test_generation_prompt(scenario: TestScenario) -> str:
        """Create a prompt for test generation."""
        return f"""
Generate comprehensive pytest test code for the following scenario:

Test Name: {scenario.name}
Description: {scenario.description}

Input Requirements:
{json.dumps(scenario.input_data, indent=2)}

Expected Output:
{json.dumps(scenario.expected_output, indent=2)}

Requirements:
1. Use pytest framework
2. Include multiple test cases covering normal and edge cases
3. Use descriptive test names
4. Include docstrings for test functions
5. Use fixtures where appropriate
6. Include parametrized tests for different input scenarios

Generate the test code now. Wrap it in ```python and ``` markers.
"""
    
    @staticmethod
    def _extract_code_from_response(response: str) -> str:
        """Extract code from LLM response (removes markdown markers)."""
        # Remove markdown code blocks if present
        if "```python" in response:
            code = response.split("```python")[1].split("```")[0]
        elif "```" in response:
            code = response.split("```")[1].split("```")[0]
        else:
            code = response
        
        return code.strip()
    
    @staticmethod
    def _create_pr_description(scenarios: list[TestScenario]) -> str:
        """Create a description for the PR."""
        description = "## Auto-generated Code\n\n"
        description += "This PR contains auto-generated code and tests based on the following scenarios:\n\n"
        
        for scenario in scenarios:
            description += f"- **{scenario.name}**: {scenario.description}\n"
        
        description += "\n### Generated Files\n"
        description += "- Implementation files\n"
        description += "- Corresponding test files\n"
        description += "\n### Notes\n"
        description += "- Review the code for any necessary adjustments\n"
        description += "- All tests should pass before merging\n"
        
        return description
    
    def run(
        self, 
        test_scenarios: list[TestScenario],
        execute_commit: bool = True
    ) -> dict:
        """
        Run the agent workflow.
        
        Args:
            test_scenarios: List of test scenarios to process
            execute_commit: Whether to actually commit to GitHub
            
        Returns:
            Workflow result dictionary
        """
        logger.info(f"Starting agent workflow with {len(test_scenarios)} scenarios")
        
        # Create initial state
        initial_state: AgentState = {
            "test_scenarios": test_scenarios,
            "generated_code": {},
            "test_code": {},
            "messages": [],
            "github_result": {},
            "branch_name": "",
            "error": ""
        }
        
        # Run workflow
        result = self.workflow.invoke(initial_state)
        
        return {
            "status": "success" if not result.get("error") else "failed",
            "generated_code": result.get("generated_code", {}),
            "test_code": result.get("test_code", {}),
            "github_result": result.get("github_result", {}),
            "error": result.get("error", "")
        }
