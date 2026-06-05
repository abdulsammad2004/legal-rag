#!/bin/bash
# Script to push code to GitHub using the token stored in Replit secrets

# Remove any lock files
rm -f .git/config.lock .git/index.lock

# Remove old origin and add correct one
git remote remove origin 2>/dev/null
git remote add origin https://$GITHUB_PERSONAL_ACCESS_TOKEN@github.com/abdulsammad2004/legal-rag.git

# Push to GitHub
git push -u origin main
