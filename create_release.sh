#!/bin/bash
# Azure OpenAI Lab Pack - Release Helper
# This script helps prepare the lab pack for distribution

echo "🚀 Azure OpenAI Lab Pack Release Helper"
echo "======================================"

# Get current directory name
CURRENT_DIR=$(basename "$PWD")
RELEASE_NAME="azure_openai_lab_pack_final"

echo "Current directory: $CURRENT_DIR"

# If we're not in the right directory, warn user
if [ "$CURRENT_DIR" != "$RELEASE_NAME" ]; then
    echo "⚠️  Warning: Current directory is '$CURRENT_DIR'"
    echo "   Expected: '$RELEASE_NAME'"
    echo "   Consider renaming directory for consistency"
fi

echo ""
echo "📋 Pre-release Checklist:"
echo "========================"

# Check for required files
required_files=(
    "index.html"
    "README.md"
    "requirements.txt"
    "env.example" 
    "validate_setup.py"
    "cost_tracker.py"
    "Workbook.md"
    "Makefile"
    "setup_env.sh"
)

missing_files=()
for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file"
    else
        echo "❌ $file (missing)"
        missing_files+=("$file")
    fi
done

# Check for templates directory
if [ -d "templates" ]; then
    echo "✅ templates/ directory"
    template_count=$(find templates -name "*.py" | wc -l)
    echo "   Found $template_count Python template files"
else
    echo "❌ templates/ directory (missing)"
    missing_files+=("templates/")
fi

# Check for sample_corpus directory
if [ -d "sample_corpus" ]; then
    echo "✅ sample_corpus/ directory"
    corpus_count=$(find sample_corpus -name "*.txt" | wc -l)
    echo "   Found $corpus_count sample files"
else
    echo "❌ sample_corpus/ directory (missing)"
    missing_files+=("sample_corpus/")
fi

echo ""

if [ ${#missing_files[@]} -eq 0 ]; then
    echo "🎉 All required files present!"
    
    echo ""
    echo "📦 Ready to create release package:"
    echo "=================================="
    
    # Create zip file
    zip_name="${RELEASE_NAME}.zip"
    echo "Creating $zip_name..."
    
    # Go up one directory and create zip
    cd ..
    zip -r "$zip_name" "$CURRENT_DIR" -x "*.git*" "*__pycache__*" "*.pyc" "*/.DS_Store" "*/venv/*" "*/.venv/*" "*/node_modules/*"
    
    if [ $? -eq 0 ]; then
        echo "✅ Successfully created $zip_name"
        echo ""
        echo "📊 Package Information:"
        echo "======================"
        ls -lh "$zip_name"
        echo ""
        echo "📤 Next Steps:"
        echo "============="
        echo "1. Upload $zip_name to GitHub Releases"
        echo "2. Update download links in documentation"
        echo "3. Test download and extraction"
        echo ""
        echo "🔗 GitHub Release URLs to update:"
        echo "Direct download: https://github.com/YOUR-USERNAME/azure-openai-lab-pack/releases/latest/download/$zip_name"
        echo "Repository: https://github.com/YOUR-USERNAME/azure-openai-lab-pack"
        echo ""
        echo "📝 Replace 'YOUR-USERNAME' with your actual GitHub username"
    else
        echo "❌ Failed to create zip file"
    fi
    
else
    echo "⚠️  Missing files detected:"
    for file in "${missing_files[@]}"; do
        echo "   - $file"
    done
    echo ""
    echo "Please ensure all required files are present before creating a release."
fi

echo ""
echo "💡 Tips for GitHub Release:"
echo "=========================="
echo "1. Go to your GitHub repository"
echo "2. Click 'Releases' → 'Create a new release'"
echo "3. Tag version: v1.0.0 (or appropriate version)"
echo "4. Release title: 'Azure OpenAI Foundry Lab Pack v1.0.0'"
echo "5. Upload the ZIP file as an asset"
echo "6. Write release notes describing the lab content"
echo "7. Publish the release"
echo ""
echo "✅ Done! Run this script anytime to prepare a new release."