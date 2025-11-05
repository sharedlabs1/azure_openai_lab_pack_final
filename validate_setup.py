#!/usr/bin/env python3
"""
Azure OpenAI Setup Validation Script
===================================

This script validates your Azure OpenAI setup before starting the labs.
Run this after completing the Azure setup steps to ensure everything is configured correctly.

Usage: python validate_setup.py
"""

import os
import sys
import time
from typing import Dict, Any

def check_imports() -> bool:
    """Check if required packages are installed."""
    try:
        import openai
        from azure.identity import DefaultAzureCredential, get_bearer_token_provider
        from dotenv import load_dotenv
        print("✅ All required packages imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Run: pip install -r requirements.txt")
        return False

def check_environment_variables() -> Dict[str, Any]:
    """Check if environment variables are set."""
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = [
        "AZURE_OPENAI_ENDPOINT",
        "AZURE_OPENAI_DEPLOYMENT", 
        "AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT",
        "AZURE_OPENAI_IMAGE_DEPLOYMENT"
    ]
    
    results = {}
    all_set = True
    
    for var in required_vars:
        value = os.getenv(var)
        if value:
            print(f"✅ {var}: {value}")
            results[var] = value
        else:
            print(f"❌ {var}: Not set")
            all_set = False
    
    if not all_set:
        print("💡 Create .env file from env.example and fill in your values")
    
    return results if all_set else {}

def check_azure_cli_login() -> bool:
    """Check if Azure CLI is logged in."""
    import subprocess
    try:
        result = subprocess.run(
            ["az", "account", "show"], 
            capture_output=True, 
            text=True, 
            check=True
        )
        print("✅ Azure CLI is logged in")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Azure CLI not logged in or not installed")
        print("💡 Run: az login")
        return False

def test_azure_openai_connection(env_vars: Dict[str, str]) -> bool:
    """Test connection to Azure OpenAI."""
    try:
        from openai import OpenAI
        from azure.identity import DefaultAzureCredential, get_bearer_token_provider
        
        # Set up token provider
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(), 
            "https://cognitiveservices.azure.com/.default"
        )
        
        # Create client
        client = OpenAI(
            base_url=f"{env_vars['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
            api_key=token_provider
        )
        
        print("🔄 Testing Azure OpenAI connection...")
        start_time = time.time()
        
        # Test chat completion
        response = client.chat.completions.create(
            model=env_vars["AZURE_OPENAI_DEPLOYMENT"],
            messages=[
                {"role": "user", "content": "Respond with exactly: 'Azure OpenAI setup validation successful!'"}
            ],
            max_tokens=50
        )
        
        end_time = time.time()
        response_time = (end_time - start_time) * 1000
        
        content = response.choices[0].message.content
        print(f"✅ Chat API working! Response: {content}")
        print(f"📊 Response time: {response_time:.0f}ms")
        print(f"📊 Tokens used: {response.usage.total_tokens}")
        
        return True
        
    except Exception as e:
        print(f"❌ Azure OpenAI connection failed: {e}")
        print("💡 Check your endpoint, deployment names, and RBAC permissions")
        return False

def test_embeddings_deployment(env_vars: Dict[str, str]) -> bool:
    """Test embeddings deployment."""
    try:
        from openai import OpenAI
        from azure.identity import DefaultAzureCredential, get_bearer_token_provider
        
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(), 
            "https://cognitiveservices.azure.com/.default"
        )
        
        client = OpenAI(
            base_url=f"{env_vars['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
            api_key=token_provider
        )
        
        print("🔄 Testing embeddings deployment...")
        
        response = client.embeddings.create(
            model=env_vars["AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT"],
            input="Test embedding"
        )
        
        print(f"✅ Embeddings API working! Vector dimension: {len(response.data[0].embedding)}")
        return True
        
    except Exception as e:
        print(f"❌ Embeddings deployment test failed: {e}")
        return False

def print_summary(results: Dict[str, bool]) -> None:
    """Print validation summary."""
    print("\n" + "="*50)
    print("🏁 VALIDATION SUMMARY")
    print("="*50)
    
    total_tests = len(results)
    passed_tests = sum(results.values())
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} {test_name}")
    
    print(f"\nTests passed: {passed_tests}/{total_tests}")
    
    if passed_tests == total_tests:
        print("\n🎉 All validations passed! You're ready to start the labs.")
        print("👉 Open index.html in your browser and begin with Lab 1")
    else:
        print("\n⚠️  Some validations failed. Please fix the issues above before proceeding.")
        print("💡 Check the Azure setup section in index.html for detailed instructions")

def main():
    """Main validation function."""
    print("🔍 Azure OpenAI Lab Setup Validation")
    print("="*40)
    
    results = {}
    
    # Test 1: Check imports
    results["Package Imports"] = check_imports()
    
    # Test 2: Check environment variables
    print("\n📋 Checking environment variables...")
    env_vars = check_environment_variables()
    results["Environment Variables"] = bool(env_vars)
    
    # Test 3: Check Azure CLI login
    print("\n🔐 Checking Azure CLI login...")
    results["Azure CLI Login"] = check_azure_cli_login()
    
    # Test 4: Test Azure OpenAI connection (only if previous tests pass)
    if all([results.get("Package Imports"), results.get("Environment Variables"), results.get("Azure CLI Login")]):
        print("\n🌐 Testing Azure OpenAI connection...")
        results["Azure OpenAI Chat"] = test_azure_openai_connection(env_vars)
        
        # Test 5: Test embeddings deployment
        if results["Azure OpenAI Chat"]:
            results["Embeddings Deployment"] = test_embeddings_deployment(env_vars)
    else:
        print("\n⏭️  Skipping Azure OpenAI tests due to previous failures")
        results["Azure OpenAI Chat"] = False
        results["Embeddings Deployment"] = False
    
    # Print summary
    print_summary(results)

if __name__ == "__main__":
    main()