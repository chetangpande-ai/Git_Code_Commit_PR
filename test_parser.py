"""
Test scenario parser for extracting requirements from test cases.
"""

import re
from dataclasses import dataclass
from typing import Optional
import yaml
import json
import logging

logger = logging.getLogger(__name__)


@dataclass
class TestScenario:
    """Represents a parsed test scenario."""
    name: str
    description: str
    input_data: dict
    expected_output: dict
    language: str = "python"
    framework: str = "pytest"
    file_path: Optional[str] = None


class TestParser:
    """Parse test scenarios from various formats."""
    
    @staticmethod
    def parse_yaml(yaml_content: str) -> list[TestScenario]:
        """Parse test scenarios from YAML format."""
        try:
            data = yaml.safe_load(yaml_content)
            scenarios = []
            
            for test in data.get('tests', []):
                scenario = TestScenario(
                    name=test.get('name', ''),
                    description=test.get('description', ''),
                    input_data=test.get('input', {}),
                    expected_output=test.get('expected', {}),
                    language=test.get('language', 'python'),
                    framework=test.get('framework', 'pytest')
                )
                scenarios.append(scenario)
                logger.info(f"Parsed test scenario: {scenario.name}")
            
            return scenarios
        except yaml.YAMLError as e:
            logger.error(f"Failed to parse YAML: {e}")
            raise
    
    @staticmethod
    def parse_json(json_content: str) -> list[TestScenario]:
        """Parse test scenarios from JSON format."""
        try:
            data = json.loads(json_content)
            scenarios = []
            
            for test in data.get('tests', []):
                scenario = TestScenario(
                    name=test.get('name', ''),
                    description=test.get('description', ''),
                    input_data=test.get('input', {}),
                    expected_output=test.get('expected', {}),
                    language=test.get('language', 'python'),
                    framework=test.get('framework', 'pytest')
                )
                scenarios.append(scenario)
                logger.info(f"Parsed test scenario: {scenario.name}")
            
            return scenarios
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON: {e}")
            raise
    
    @staticmethod
    def parse_plain_text(text_content: str) -> list[TestScenario]:
        """Parse test scenarios from plain text format."""
        scenarios = []
        current_test = {}
        
        lines = text_content.strip().split('\n')
        i = 0
        
        while i < len(lines):
            line = lines[i].strip()
            
            if line.startswith('TEST:'):
                if current_test:
                    scenario = TestScenario(**current_test)
                    scenarios.append(scenario)
                
                current_test = {
                    'name': line.replace('TEST:', '').strip(),
                    'description': '',
                    'input_data': {},
                    'expected_output': {}
                }
            elif line.startswith('DESCRIPTION:'):
                current_test['description'] = line.replace('DESCRIPTION:', '').strip()
            elif line.startswith('INPUT:'):
                i += 1
                inputs = {}
                while i < len(lines) and not lines[i].strip().startswith(('TEST:', 'EXPECTED:', 'OUTPUT:')):
                    if ':' in lines[i]:
                        key, value = lines[i].split(':', 1)
                        inputs[key.strip()] = value.strip()
                    i += 1
                current_test['input_data'] = inputs
                i -= 1
            elif line.startswith('EXPECTED:'):
                i += 1
                expected = {}
                while i < len(lines) and not lines[i].strip().startswith(('TEST:', 'INPUT:')):
                    if ':' in lines[i]:
                        key, value = lines[i].split(':', 1)
                        expected[key.strip()] = value.strip()
                    i += 1
                current_test['expected_output'] = expected
                i -= 1
            
            i += 1
        
        if current_test:
            scenario = TestScenario(**current_test)
            scenarios.append(scenario)
        
        logger.info(f"Parsed {len(scenarios)} test scenarios from plain text")
        return scenarios
