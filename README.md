# Azure OpenAI Foundry Lab Pack — Complete Beginner's Guide

A comprehensive hands-on lab pack designed for complete beginners to learn Azure OpenAI Foundry from scratch. No prior Azure experience required!

## 📥 Download the Lab Pack

Get the latest version of this lab pack:

- **Direct Download**: [azure_openai_lab_pack_final.zip](https://github.com/your-username/azure-openai-lab-pack/releases/latest/download/azure_openai_lab_pack_final.zip)
- **GitHub Repository**: [https://github.com/your-username/azure-openai-lab-pack](https://github.com/your-username/azure-openai-lab-pack)
- **Alternative**: Clone with `git clone https://github.com/your-username/azure-openai-lab-pack.git`

## 🌱 New to Azure? Start Here!

This lab pack assumes **zero** prior knowledge of Azure and walks you through every step from creating your first Azure account to building production-ready AI applications.

## 🚀 Quick Start Path

1. **📥 Download**: Get the [lab pack ZIP file](https://github.com/your-username/azure-openai-lab-pack/releases/latest/download/azure_openai_lab_pack_final.zip) and extract it
2. **🌱 Complete Beginner Setup**: Open `index.html` → Click "Start Here" → Follow Step 0-5
3. **☁️ Azure OpenAI Foundry Setup**: Complete the Azure resource creation and model deployment  
4. **🎯 Run the Labs**: Execute Labs 1-6 to build your expertise
5. **📊 Analyze & Optimize**: Learn production monitoring and cost management

## 📋 What You'll Need (We'll help you get it all!)

### Before Starting:
- A computer with internet access
- An email address
- A phone number (for Azure verification)
- A credit card (for Azure verification - won't be charged during free period)

### We'll Help You Install:
- Azure CLI
- Python 3.8+
- Required packages and dependencies

## 🎯 Learning Path Overview

### Phase 1: Azure Fundamentals (30 minutes)
- **Step 0**: Understanding Azure and Azure OpenAI Foundry
- **Step 1**: Creating your Azure account ($200 free credit)
- **Step 2**: Installing required tools (Azure CLI, Python)
- **Step 3**: Connecting to Azure via command line
- **Step 4**: Requesting Azure OpenAI access (1-3 days approval)
- **Step 5**: Setting up your local development environment

### Phase 2: Azure OpenAI Foundry Setup (45 minutes)
- Creating your Azure OpenAI resource
- Accessing Azure AI Foundry Studio (ai.azure.com)
- Deploying AI models (Chat, Embeddings, Images)
- Setting up authentication and security
- Testing your complete setup

### Phase 3: Hands-on Labs (2-3 hours)
- **Lab 1**: Basic chat with Azure AD authentication
- **Lab 2**: Streaming responses and real-time interaction
- **Lab 3**: Embeddings and Retrieval-Augmented Generation (RAG)
- **Lab 4**: Image generation with DALL-E
- **Lab 5**: Responses API exploration
- **Lab 6**: Production readiness and monitoring

## 🆕 What's New in Azure OpenAI Foundry

Azure OpenAI Foundry represents the next evolution of Azure AI services, combining:
- **Azure OpenAI Service**: Access to GPT-4, GPT-3.5, DALL-E, and more
- **Azure AI Studio**: Visual development and deployment tools  
- **Unified Management**: Single interface for all AI operations
- **Enterprise Security**: Built-in compliance and governance

## 🔧 Easy Environment Setup

```bash
# 1. Download and extract the lab pack
wget https://github.com/your-username/azure-openai-lab-pack/releases/latest/download/azure_openai_lab_pack_final.zip
unzip azure_openai_lab_pack_final.zip
cd azure_openai_lab_pack_final

# 2. One-command environment setup
make venv
# OR step-by-step:
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Connect to Azure (opens browser)
az login

# 4. Configure your settings
cp env.example .env
# Edit .env with your values (we'll show you how)

# 5. Validate everything works
python validate_setup.py
```

## 📖 Interactive Learning Guide

Open `index.html` in your browser for:
- **🌱 Complete Beginner Section**: Assumes zero Azure knowledge
- **☁️ Azure Setup Guide**: Step-by-step resource creation
- **💻 Code Examples**: Copy-paste ready with explanations
- **🔍 Troubleshooting**: Common issues and solutions
- **📊 Production Guidance**: Monitoring, security, and cost management

## 💰 Cost Information

### Free Tier Benefits:
- **Azure Free Account**: $200 credit for 30 days (plenty for learning)
- **These Labs**: Typically cost $0.50-$1.00 total (well within free credit)
- **Model Deployments**: Free to create and manage
- **Foundry Studio**: No additional charges for the interface

### Important Cost Clarifications:
- **❌ No "forever free" tier**: Azure OpenAI is a premium service with usage-based pricing
- **✅ Effectively free for learning**: $200 credit covers months of learning
- **⚠️ Credit card required**: For identity verification (won't be charged during free period)
- **📊 Transparent pricing**: ~$0.15 per 1M tokens for gpt-4o-mini

### Free Alternatives for Practice:
- **OpenAI ChatGPT**: Free tier at chat.openai.com
- **Google AI Studio**: Free Gemini API quota
- **Hugging Face**: Free model inference
- **Local models**: Ollama and similar tools

### After Free Period:
- **Pay-as-you-go**: Only pay for what you use
- **Spending controls**: Set budgets and alerts
- **Academic programs**: Azure for Students offers additional credits

## �️ Built-in Security

- **Azure AD Authentication**: Enterprise-grade security (no API keys required)
- **Role-Based Access Control**: Minimal permissions principle
- **Content Filtering**: Automatic safety measures
- **Audit Logging**: Track all usage and costs

## 🚨 Beginner-Friendly Help

### Common Questions:
- **"I've never used Azure before"** → Perfect! Start with the "🌱 Start Here" section
- **"Will this cost money?"** → Not during the free $200 credit period (labs cost ~$1)
- **"How long does setup take?"** → ~1 hour if Azure OpenAI access is approved
- **"Do I need programming experience?"** → Basic Python helpful but not required

### Getting Stuck?
1. Check the troubleshooting section in `index.html`
2. Run `python validate_setup.py` to diagnose issues
3. Ensure Azure OpenAI access is approved
4. Verify all deployment names match exactly

## 🔗 Essential Resources for Beginners

- [Azure Free Account](https://azure.microsoft.com/free/) - Get your $200 credit
- [Azure OpenAI Access Request](https://aka.ms/oai/access) - Required approval form
- [Azure AI Foundry Studio](https://ai.azure.com) - New unified interface
- [Azure Portal](https://portal.azure.com) - Traditional Azure management
- [Azure OpenAI Documentation](https://docs.microsoft.com/azure/cognitive-services/openai/)

---

**Ready to begin your Azure AI journey?** 

👉 Open `index.html` in your browser and click the green "🌱 Start Here" button!

**No Azure experience required** - we'll guide you through everything step by step.
