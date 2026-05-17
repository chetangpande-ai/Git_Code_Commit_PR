#!/usr/bin/env python3
"""
Test script to demonstrate code generation without GitHub operations.
"""

import sys
import os
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

from code_generator_agent import CodeGenAgent
from test_parser import TestParser
from dotenv import load_dotenv

def test_code_generation():
    """Test code generation from test scenarios."""
    
    print("\n" + "="*70)
    print("🧪 CODE GENERATION TEST")
    print("="*70)
    
    # Load environment
    load_dotenv()
    groq_key = os.getenv("GROQ_API_KEY")
    
    if not groq_key:
        print("❌ GROQ_API_KEY not found in environment")
        return False
    
    # Parse test scenarios
    print("\n📝 Step 1: Parsing test scenarios...")
    with open("example_tests.yaml", "r") as f:
        scenarios = TestParser.parse_yaml(f.read())
    print(f"✅ Parsed {len(scenarios)} scenarios:")
    for scenario in scenarios:
        print(f"   - {scenario.name}: {scenario.description}")
    
    # Initialize agent
    print("\n🤖 Step 2: Initializing code generation agent...")
    model_name = os.getenv("MODEL_NAME", "mixtral-8x7b-32768")
    agent = CodeGenAgent(groq_key, model_name)
    print(f"✅ Agent initialized with model: {model_name}")
    
    # Generate code
    print("\n⚙️  Step 3: Generating code from scenarios...")
    result = agent.run(scenarios, execute_commit=False)
    
    # Display results
    print("\n" + "="*70)
    print("📊 GENERATION RESULTS")
    print("="*70)
    
    print(f"\n✅ Generated Code Files ({len(result['generated_code'])}):")
    for filename, code in result['generated_code'].items():
        print(f"\n📄 {filename}")
        print(f"   Lines: {len(code.splitlines())}")
        print(f"   Preview:")
        # Show first few lines
        lines = code.split('\n')[:5]
        for line in lines:
            if line.strip():
                print(f"   > {line[:70]}")
    
    print(f"\n✅ Generated Test Files ({len(result['test_code'])}):")
    for filename, code in result['test_code'].items():
        print(f"\n📄 {filename}")
        print(f"   Lines: {len(code.splitlines())}")
        print(f"   Preview:")
        # Show first few lines
        lines = code.split('\n')[:5]
        for line in lines:
            if line.strip():
                print(f"   > {line[:70]}")
    
    # Save to files for inspection
    print("\n" + "="*70)
    print("💾 SAVING GENERATED CODE")
    print("="*70)
    
    output_dir = Path("generated_code")
    output_dir.mkdir(exist_ok=True)
    
    for filename, code in result['generated_code'].items():
        filepath = output_dir / filename
        filepath.write_text(code, encoding='utf-8')
        print(f"✅ Saved: {filepath}")
    
    for filename, code in result['test_code'].items():
        filepath = output_dir / filename
        filepath.write_text(code, encoding='utf-8')
        print(f"✅ Saved: {filepath}")
    
    print(f"\n📁 All files saved to: {output_dir}")
    
    if result.get('error'):
        print(f"\n⚠️  Error: {result['error']}")
        return False
    
    print("\n" + "="*70)
    print("✨ TEST PASSED - Code generation successful!")
    print("="*70 + "\n")
    
    return True


if __name__ == "__main__":
    success = test_code_generation()
    sys.exit(0 if success else 1)
