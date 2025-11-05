# Download Links Setup Instructions

This file contains instructions for setting up the actual download links for the Azure OpenAI Lab Pack.

## Current Placeholder Links

The following files contain placeholder GitHub links that need to be updated:

### Files to Update:
1. `index.html` (2 locations)
2. `README.md` (3 locations)

### Placeholder URL Pattern:
```
https://github.com/your-username/azure-openai-lab-pack/releases/latest/download/azure_openai_lab_pack_final.zip
```

## Setup Instructions

### Option 1: GitHub Repository (Recommended)

1. **Create GitHub Repository:**
   ```bash
   # Create new repository on GitHub named 'azure-openai-lab-pack'
   git init
   git add .
   git commit -m "Initial Azure OpenAI Lab Pack release"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/azure-openai-lab-pack.git
   git push -u origin main
   ```

2. **Create Release:**
   - Run `./create_release.sh` to generate ZIP file
   - Go to GitHub → Releases → "Create a new release"
   - Tag: `v1.0.0`
   - Title: `Azure OpenAI Foundry Lab Pack v1.0.0`
   - Upload the generated ZIP file
   - Publish release

3. **Update Links:**
   Replace `your-username` with your GitHub username in:
   - `index.html` (search for "your-username")
   - `README.md` (search for "your-username")

### Option 2: Direct File Hosting

If you don't want to use GitHub:

1. **Upload ZIP to file hosting service:**
   - Google Drive (make public)
   - Dropbox (create public link)
   - Your own web server
   - Cloud storage (Azure Blob, AWS S3, etc.)

2. **Update links to point to your hosted file:**
   - Replace all GitHub URLs with your hosting URL
   - Update both `index.html` and `README.md`

### Option 3: Local Distribution

If distributing locally/internally:

1. **Remove download links:**
   - Update instructions to reference local file path
   - Change "Download and extract" to "Navigate to extracted folder"

2. **Update paths:**
   ```html
   <!-- Instead of download link -->
   <li>Navigate to the extracted lab pack folder</li>
   <li>Open terminal in the folder: <code>azure_openai_lab_pack_final</code></li>
   ```

## Quick Find & Replace

Use these search/replace operations:

### Replace GitHub Username:
- **Find:** `your-username`
- **Replace:** `YOUR-ACTUAL-GITHUB-USERNAME`

### Replace Repository Name (if different):
- **Find:** `azure-openai-lab-pack`
- **Replace:** `YOUR-ACTUAL-REPO-NAME`

## Verification

After updating links, verify:

1. **Download link works:** Click the download link in `index.html`
2. **GitHub link works:** Click the repository link
3. **File extracts properly:** Test the downloaded ZIP file
4. **Instructions match:** Ensure folder names in instructions match actual structure

## Example Updated URLs

After replacing placeholders:

```
Direct Download: https://github.com/microsoft/azure-openai-lab-pack/releases/latest/download/azure_openai_lab_pack_final.zip
Repository: https://github.com/microsoft/azure-openai-lab-pack
Clone URL: git clone https://github.com/microsoft/azure-openai-lab-pack.git
```

## Release Checklist

- [ ] Created GitHub repository
- [ ] Generated ZIP file with `./create_release.sh`
- [ ] Created GitHub release with ZIP file
- [ ] Updated all placeholder URLs
- [ ] Tested download links
- [ ] Verified file extraction
- [ ] Updated version numbers if needed

## Notes

- The lab pack is designed to work from any folder name
- Download links are provided for convenience
- Users can also clone the repository directly
- All paths in the labs are relative and will work regardless of folder location