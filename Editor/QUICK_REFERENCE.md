# PohLang Extensions Quick Reference

**Paused. Pre-alpha `0.0.1`.** The VS Code Marketplace listings are no longer available. Source: https://github.com/pohlang/pohlang-vsce and https://github.com/pohlang/pl-hub.

## Two Extensions, One Experience

### PohLang Language Support
**What it does**: Syntax highlighting and snippets for `.poh` files  
**Version**: 0.0.1  
**Source**: https://github.com/pohlang/pohlang-vsce

**Features**:
- ✅ Syntax highlighting (colors!)
- ✅ Code snippets (templates)
- ✅ IntelliSense (auto-complete)
- ✅ Hover docs (tooltips)
- ✅ Error detection (red squiggles)

---

### PLHub
**What it does**: Runs your code and manages projects  
**Version**: 0.0.1  
**Source**: https://github.com/pohlang/pl-hub

**Features**:
- ✅ Run files (Ctrl+F5)
- ✅ Create projects
- ✅ Update runtime
- ✅ Manage versions
- ✅ SDK integration

---

## 🚀 Quick Start (1 Minute)

### Marketplace installs
The Marketplace packages are unavailable. Use the source repositories above, or the last published PohLang SDK from https://github.com/pohlang/Pohlang/releases/tag/v0.6.6.

### Write Your First Program
```pohlang
# hello.poh
Write "Hello, PohLang!"
```

### Run It
Press **Ctrl+F5** or right-click → **PL-Hub: Run File**

---

## 🎯 Which Extension Do I Need?

| Task | Language Extension | PLHub Extension |
|------|-------------------|-----------------|
| View .poh files with colors | ✅ | ❌ |
| Get code suggestions | ✅ | ❌ |
| Run .poh files | ❌ | ✅ |
| Create projects | ❌ | ✅ |
| Update PohLang | ❌ | ✅ |

**Answer**: Install **BOTH** for full experience! 🎉

---

## 📋 Current Versions

| Component | Version | Status |
|-----------|---------|--------|
| PohLang Runtime | v0.6.0 | Latest |
| Language Extension | v0.0.1 | Paused |
| PLHub Extension | v0.0.1 | Paused |

**All updated**: October 12, 2025

---

## 🔧 Common Commands

### PL-Hub Commands (Ctrl+Shift+P)
- `PL-Hub: Run File` - Execute current .poh file (Ctrl+F5)
- `PL-Hub: Create Project` - Start new PohLang project
- `PL-Hub: Update Language` - Get latest runtime
- `PL-Hub: Show SDK Versions` - Check installed versions

---

## ❓ Troubleshooting

### No syntax highlighting?
The Marketplace listing is gone. Build the language extension from https://github.com/pohlang/pohlang-vsce.

### Can't run files?
Install the last published PohLang runtime, or build the current `0.0.1` source. The PLHub editor source is in https://github.com/pohlang/pl-hub.

### Extensions conflicting?
The project is paused. There are no newer Marketplace builds.

---

## 📖 More Info

- **Full Guide**: See `EXTENSION_SEPARATION.md`
- **Versions**: See `VERSION_COMPATIBILITY.md`
- **Changelog**: Check extension CHANGELOG.md files
- **Issues**: https://github.com/pohlang/Pohlang/issues

---

**TL;DR**: Install both extensions, press Ctrl+F5 to run code. That's it! 🚀
