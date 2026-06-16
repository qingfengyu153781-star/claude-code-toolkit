# Rule 05: ML Training Startup

> **Savings: ~85%** | Eliminates the sequential debug-fix-restart loop.

## The Problem

Training script → fail → fix one error → restart → fail on next error → fix → restart → ...

**Real case:** 8 sequential restarts for a LoRA training script. Each restart = 5-10 min GPU idle + token cost. Total waste: ~2 hours.

## The Rules

### 0. API Surface Check FIRST

Before writing ANY code that calls a library:
```python
import inspect
sig = inspect.signature(target_function)
print(list(sig.parameters.keys()))
```

Never assume parameter names, return value counts, or defaults. Check.

### 1. Dependency Isolation

ML training = create virtual environment FIRST. Not after writing code.
```
1. python -m venv venv/
2. pip install torch torchvision --index-url <correct-cuda-url>
3. pip install diffusers transformers peft ...
4. python -c "import torch,diffusers; print('OK')"
5. NOW start writing training code
```

### 2. VRAM Phased Loading (8GB cards)

```
Phase 1 (Caching):  GPU = VAE + TextEncoders | CPU = UNet
Phase 2 (Training): GPU = UNet+LoRA only        | CPU = VAE + TextEncoders
```

Never load all models simultaneously on consumer GPUs.

### 3. Batch All Errors Before Restart

```
WRONG: See 1 error → fix → restart → see next → fix → restart (×8)
RIGHT: Read FULL traceback → list ALL issues → fix ALL → ONE restart
```

### 4. Windows ML Pre-Checks

```bash
# 1. HF symlink permission
python -c "import os; os.symlink('x','y'); os.unlink('y')"

# 2. CUDA architecture compatibility
python -c "import torch; print(torch.cuda.get_device_capability())"

# 3. bfloat16 support (RTX 50 series needs it)
python -c "import torch; print(torch.cuda.is_bf16_supported())"
```

### 5. dtype Defense in Depth

```python
# Layer 1: Model loading
pipe = Pipeline.from_single_file(..., torch_dtype=torch.bfloat16)

# Layer 2: Input tensors
latent = batch["latent"].to(device, dtype=torch.bfloat16)

# Layer 3: Autocast safety net
with torch.autocast(device_type="cuda", dtype=torch.bfloat16):
    output = model(input)
```

## Results (Real Session)

| Metric | Before | After |
|--------|--------|-------|
| Startup attempts | 8 | 1 |
| Time to first successful step | ~2 hours | ~15 min |
| GPU idle time | ~90 min | 0 |
| Token cost (debug loops) | ~$8 | ~$1 |
