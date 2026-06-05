# Fix: GitHub Authentication Failed

## The Problem
GitHub stopped supporting password authentication for git operations in 2021.
You MUST use a **Personal Access Token** instead.

---

## Step 1: Generate a Personal Access Token (Classic)

1. Go to: https://github.com/settings/tokens
2. Click **"Generate new token (classic)"**
3. Give it a name: `Replit Push`
4. Under **Expiration**, select **No expiration** (or 30 days if you prefer)
5. Under **Scopes**, check these boxes:
   - ☑ **repo** (Full control of private repositories)
6. Click **"Generate token"** at the bottom
7. **COPY THE TOKEN IMMEDIATELY** (you won't see it again!)

It looks like: `ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

---

## Step 2: Push Again

In your Replit shell, run:
```bash
git push -u origin main
```

When prompted for password, paste your **Personal Access Token** (not your GitHub password).

---

## Alternative: Store Token in URL (No Password Prompt)

If you don't want to type the token every time, run:

```bash
git remote set-url origin https://YOUR_TOKEN@github.com/abdulsammad2004/legal-rag.git
```

Replace `YOUR_TOKEN` with your actual token. Then push:
```bash
git push -u origin main
```

---

## Alternative: Use SSH Key (Recommended for Long-Term)

1. Generate SSH key in Replit:
```bash
ssh-keygen -t ed25519 -C "your-email@example.com"
# Press Enter 3 times to accept defaults
```

2. Copy the public key:
```bash
cat ~/.ssh/id_ed25519.pub
```

3. Go to https://github.com/settings/keys
4. Click **"New SSH key"**
5. Paste the key, name it "Replit"
6. Save

7. Switch to SSH URL:
```bash
git remote set-url origin git@github.com:abdulsammad2004/legal-rag.git
```

8. Push:
```bash
git push -u origin main
```

---

## Quick Checklist

- [ ] Token generated at https://github.com/settings/tokens
- [ ] Token has **repo** scope checked
- [ ] Token copied to clipboard
- [ ] Ran `git push -u origin main`
- [ ] Pasted token when prompted for password
