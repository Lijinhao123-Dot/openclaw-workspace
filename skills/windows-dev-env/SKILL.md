---
name: windows-dev-env
description: >
  Windows development environment setup and optimization.
  Trigger: "setup dev environment", "configure Windows", "install development tools on Windows".
---

# Windows Development Environment Setup

## When to Use
- Setting up a new Windows machine for development
- Configuring Python/Node.js/Git environments
- Installing CLI tools
- PATH configuration issues

## Essential Tools Installation

### 1. Package Managers (Install First)

```powershell
# Winget (built into Windows 10/11)
winget --version

# Install common tools via winget
winget install Git.git
winget install Python.Python.3.11
winget install NodeJS.LTS
winget install GitHub.cli
```

### 2. Python Setup

```powershell
# Check Python version
python --version

# Install packages (use tsinghua mirror for China)
pip install [package] -i https://pypi.tuna.tsinghua.edu.cn/simple

# Add to PATH (if not auto)
[Environment]::SetEnvironmentVariable("Path", 
    [Environment]::GetEnvironmentVariable("Path", "User") + ";C:\Python\Python311", 
    "User")
```

### 3. Git Setup

```powershell
# Install Git SSH key
ssh-keygen -t ed25519 -C "your_email@qq.com"

# Copy public key to GitHub
Get-Content ~/.ssh/id_ed25519.pub | clip

# Configure Git
git config --global user.name "Your Name"
git config --global user.email "your_email@qq.com"
```

### 4. Node.js/npm

```powershell
# Check npm version
npm --version

# Install global packages
npm install -g [package]

# Chinese npm mirror
npm config set registry https://registry.npmmirror.com
```

## PATH Configuration

### Add to User PATH (No Admin Required)
```powershell
[Environment]::SetEnvironmentVariable("Path", 
    [Environment]::GetEnvironmentVariable("Path", "User") + ";C:\new\tool\bin", 
    "User")
```

### Verify PATH
```powershell
$env:Path -split ';'
```

## Common Issues & Fixes

### Issue: "Command not found" after install
**Fix:** Restart terminal or run `$env:Path = [Environment]::GetEnvironmentVariable("Path","User") + ";" + [Environment]::GetEnvironmentVariable("Path","Machine")`

### Issue: Permission denied
**Fix:** Run PowerShell as Administrator, or use User-level installation

### Issue: Chinese characters garbled in terminal
**Fix:** 
```powershell
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
```

## Directory Structure Recommendation

```
C:\Users\[username]\
├── Projects\           # Development projects
├── Tools\              # Portable tools
├── Downloads\           # Downloads (clean regularly)
├── Desktop\             # Desktop (clean regularly)
└── .ssh\               # SSH keys
```

## Verify Setup

```powershell
# Check all tools
python --version
node --version
npm --version
git --version
gh --version

# Check PATH
$env:Path -split ';' | Select-String "Python\|node\|Git"
```

## Quick Setup Script

```powershell
# Install essential tools
winget install Git.git --silent --accept-package-agreements
winget install Python.Python.3.11 --silent --accept-package-agreements
winget install NodeJS.LTS --silent --accept-package-agreements
winget install GitHub.cli --silent --accept-package-agreements

# Configure npm mirror
npm config set registry https://registry.npmmirror.com

# Configure Python mirror
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```
