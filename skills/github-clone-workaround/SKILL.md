---
name: github-clone-workaround
description: >
  Workarounds when GitHub clone/push fails due to network issues.
  Trigger: "git clone failed", "GitHub connection timeout", "443 error", "connection refused".
---

# GitHub Clone Workaround Skill

## When to Use
- `git clone` fails with 443 timeout
- `git push` fails with connection reset
- GitHub.com unreachable
- `npm install` from GitHub fails
- GitHub SSH/HTTPS authentication fails

## Diagnosis First
```bash
# Check if GitHub is reachable
curl -I https://github.com

# Check DNS
nslookup github.com

# Check git remote
git remote -v
```

## Workaround 1: Use SSH Instead of HTTPS

### Setup SSH Key
```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add public key to GitHub:
# https://github.com/settings/keys
```

### Switch to SSH
```bash
git remote set-url origin git@github.com:username/repo.git
```

## Workaround 2: Download ZIP Instead of Clone

```bash
# Get the ZIP URL
# https://github.com/USER/REPO/archive/refs/heads/main.zip

# Download with PowerShell
Invoke-WebRequest -Uri "URL" -OutFile "repo.zip"

# Or use curl
curl -L -o repo.zip "URL"

# Extract
Expand-Archive -Path "repo.zip" -DestinationPath "dest"
```

## Workaround 3: Use GitHub CLI

```bash
# Install gh first
winget install GitHub.cli

# Login
gh auth login

# Clone with gh
gh repo clone username/repo [destination]
```

## Workaround 4: Use a Mirror/Proxy

### Chinese Mirrors for npm
```bash
npm install [package] -i https://registry.npmmirror.com
```

### GitHub Raw via Mirror
```bash
# Use ghproxy.com
curl https://ghproxy.com/https://github.com/user/repo/archive/main.zip -o repo.zip

# Use gitee.com as mirror (for public repos)
# Fork to gitee.com, then clone from gitee
```

## Workaround 5: Deep Clone (Less Data)

```bash
# Shallow clone (faster)
git clone --depth=1 https://github.com/user/repo.git

# If partial clone works but full fails
git clone --depth=1 --single-branch https://github.com/user/repo.git
```

## When All Else Fails

1. Use browser to download ZIP manually
2. Transfer file to target machine
3. Extract and use `pip install -e .` or manual setup

## Prevention Tips
- Keep SSH keys configured for GitHub
- Have a VPN/proxy ready for China networks
- Mirror critical repos locally
- Use `gh` CLI as backup tool
