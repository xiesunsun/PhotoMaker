---
description: User-defined Git development workflow
---

1. Start Phase
```bash
git checkout main
git pull
git checkout -b feat/init-project  # Example branch name
```

2. Development Phase (Manual)
- Make changes...
- `git status`
- `git add .`
- `git commit -m "description"`

3. Upload Phase
```bash
git push -u origin feat/init-project
```
