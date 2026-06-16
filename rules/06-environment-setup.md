# Rule 06: Environment Setup

> **Savings: ~70%** | Stop wasting tokens on dependency hell.

## The Problem

Installing GPU/ML tools → DLL errors → try random fixes → more errors → spiral → 30+ rounds wasted.

**Real case:** CGQA community package — missing python.exe, CUDA too old, .pyd compiled for wrong Python version. 3 rounds of fixes → abandoned → extracted model files only → pip install → worked.

## The Rules

### 0. GPU Compatibility Pre-Check (HIGHEST PRIORITY)

Before installing ANY GPU tool:
```bash
python -c "import torch; print('torch:', torch.__version__); print('cuda:', torch.version.cuda); print('gpu:', torch.cuda.get_device_name(0))"
```

Verify the triangle:
- GPU architecture (RTX 50 = sm_120 → CUDA 12.8+)
- CUDA version (sm_120 needs 12.8+)
- PyTorch version (CUDA 12.8 needs torch 2.7+ nightly)

Mismatch → notify user with options (upgrade/CPU/abandon). Don't proceed blind.

### 1. Two-Round Give-Up

Environment fixes: MAX 2 rounds.
- Round 1: Diagnose + attempt fix
- Round 2: Alternative approach
- Round 3: MUST stop and ask user

Applies to: pip failures, CUDA errors, DLL missing, segfaults, broken community packages.
Does NOT apply to: code logic bugs, prompt iteration.

### 2. Community Packages = Data Source Only

Chinese community packages (7z/rar/embedded Python) often have:
- Missing python.exe/python.dll (antivirus deleted)
- Outdated CUDA (CUDA 11 vs new GPU)
- .pyd compiled for specific Python version

Strategy: Extract models/data → system Python + pip install → delete package (save 10GB+).

### 3. pip install BEFORE source compilation

```
1. pip install <package>  ← try this FIRST
2. --no-binary only if #1 fails
3. cmake/gcc errors → search cp312 wheel → abandon source build
```

### 4. Archive Tools Anti-Stuck

Windows: prefer `unzip` (bash built-in).
Bandizip CLI: ALWAYS add `-y` or `-aoa` to skip prompts.
Background task stuck → check output for `(Y)es/(S)kip` loops.

### 5. venv for ML Training

NEVER use system Python for ML training. System Python has conflicting dependencies from other projects.

```bash
python -m venv venv/
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install <dependencies>
```
