# Deploy to HuggingFace Spaces — Step-by-Step Guide

## Prerequisites

1. A **HuggingFace account** (free): [https://huggingface.co/join](https://huggingface.co/join)
2. A **Git** installed on your computer
3. Your **Pinecone API Key** and **Groq API Key** ready

---

## Step 1: Install HuggingFace CLI

Open your terminal and run:

```bash
pip install huggingface-hub
```

Then login:

```bash
huggingface-cli login
```

It will ask for your **Access Token**. Get it from:
[https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

Click "New Token" → give it a name → copy the token → paste in terminal.

---

## Step 2: Create a New Space

```bash
huggingface-cli repo create legal-rag --type space --sdk gradio
```

Replace `legal-rag` with any name you want for your Space.

---

## Step 3: Clone the Space Locally

```bash
git clone https://huggingface.co/spaces/YOUR_USERNAME/legal-rag
cd legal-rag
```

Replace `YOUR_USERNAME` with your actual HuggingFace username.

---

## Step 4: Copy Your Files

Copy these 3 files from your Replit project into this folder:

- `app.py`
- `requirements.txt`
- `README.md`

You can download them from Replit or copy-paste the content.

---

## Step 5: Commit and Push

```bash
git add .
git commit -m "Initial RAG app"
git push
```

---

## Step 6: Your App is Live!

After pushing, your app will be available at:

```
https://huggingface.co/spaces/YOUR_USERNAME/legal-rag
```

It takes about 1-2 minutes to build and deploy.

---

## How Users Will Use It

When someone opens your Space, they'll see:
1. Two API key fields (Pinecone + Groq)
2. A PDF upload area
3. A chat interface

They enter their own API keys and upload a PDF to start asking questions.

---

## Alternative: Deploy via HuggingFace Website (No CLI)

1. Go to [https://huggingface.co/spaces](https://huggingface.co/spaces)
2. Click **"Create new Space"**
3. Choose **Gradio** as the SDK
4. Name it `legal-rag`
5. Click **Create**
6. Go to **Files** tab
7. Click **Upload Files** and upload your `app.py`, `requirements.txt`, and `README.md`
8. Your app will auto-deploy!

---

## Troubleshooting

**Build fails?** Check your `requirements.txt` has all dependencies:
```
pinecone>=5.0.0
groq>=0.9.0
gradio>=4.0.0
pypdf>=4.0.0
```

**App says "API Key not set"?** The app asks users for keys in the UI. No need to set secrets in HuggingFace.

**Need to update?** Just push new files to the git repo:
```bash
git add .
git commit -m "Update app"
git push
```
