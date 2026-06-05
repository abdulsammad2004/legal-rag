# Push to GitHub — Step-by-Step Guide

## Step 1: Create a GitHub Repository

1. Go to [github.com](https://github.com) and sign in
2. Click the **+** icon → **New repository**
3. Name it `legal-rag` (or any name you want)
4. Choose **Public** or **Private**
5. Do **NOT** initialize with README (we already have one)
6. Click **Create repository**

---

## Step 2: Get Your Repository URL

After creating, you'll see a URL like:

```
https://github.com/YOUR_USERNAME/legal-rag.git
```

Copy this URL.

---

## Step 3: Configure Git in Replit (One-Time Setup)

Run these commands in the Replit Shell:

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

---

## Step 4: Add GitHub as Remote

In your Replit project, run:

```bash
git remote add origin https://github.com/YOUR_USERNAME/legal-rag.git
```

Replace `YOUR_USERNAME` and `legal-rag` with your actual values.

---

## Step 5: Push Your Code

```bash
git push -u origin main
```

If it asks for a password, use your **GitHub Personal Access Token** (not your GitHub password).

---

## Step 6: Get a GitHub Personal Access Token

1. Go to [github.com/settings/tokens](https://github.com/settings/tokens)
2. Click **Generate new token (classic)**
3. Give it a name like "Replit Push"
4. Check **repo** checkbox (for repository access)
5. Click **Generate token**
6. **Copy the token immediately** (you can't see it again)

Use this token as your password when `git push` asks.

---

## Alternative: Push via GitHub Desktop (Local Machine)

1. Download GitHub Desktop: [desktop.github.com](https://desktop.github.com)
2. Sign in with your GitHub account
3. Click **File → Clone repository**
4. Select your `legal-rag` repo
5. Copy your files from Replit into the cloned folder
6. Commit and push via GitHub Desktop

---

## After Pushing to GitHub

Your code is now on GitHub! You can:

1. **Link to HuggingFace** → Go to [huggingface.co/spaces](https://huggingface.co/spaces) → Create from GitHub
2. **Share with others** → They can clone your repo
3. **Track changes** → All commits are saved

---

## Quick Commands Summary

```bash
# One-time setup
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"

# Add remote
git remote add origin https://github.com/YOUR_USERNAME/legal-rag.git

# Push
git push -u origin main

# Future pushes (after the first one)
git push
```
