# AI-Powered Code Review & Bug Suggestion System

[![Base Model](https://img.shields.io/badge/Base%20Model-Qwen2.5--Coder--7B--Instruct-blue)](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct)
[![Fine-Tuning](https://img.shields.io/badge/Method-4--bit%20NF4%20QLoRA-orange)]()
[![Languages](https://img.shields.io/badge/Languages-C%2B%2B%20%7C%20Java%20%7C%20Python-green)]()
[![Backend](https://img.shields.io/badge/Backend-FastAPI-009688)]()
[![Program](https://img.shields.io/badge/CDAC-PGCP--AI%20Capstone%202026-red)]()

> **CDAC PGCP-AI Capstone Project** — An end-to-end **Trilingual (C++, Java, Python) AI Code Review, Vulnerability Detection & Automated Patch Remediation Engine** built by fine-tuning `Qwen/Qwen2.5-Coder-7B-Instruct` with 4-bit NF4 QLoRA on NVIDIA Tesla T4 GPUs, paired with AST verification, dataset entropy/saturation diagnostics, and a FastAPI service for React Monaco DiffEditor integration.

---

## Key Capabilities

- **Trilingual Bug & Security Auditing (`C++`, `Java`, `Python`)**: Detects critical CWE Top-25 vulnerabilities (SQL Injection, Buffer Overflow, Memory Leaks, Use-After-Free, Path Traversal, Resource Leaks, Null Pointer Dereference, Thread Race Conditions, Insecure Deserialization, Mutable Default Arguments) across three languages in one unified adapter.
- **Line-Grounded JSON Output**: Indexes incoming code by 1-based line numbers (`1: ...`, `2: ...`) and enforces a strict JSON contract (`summary`, `severityScore`, `issues`, `refactoredCode`) designed for side-by-side Monaco `DiffEditor` rendering.
- **Anti-False-Positive Guardrails**: Explicitly balances vulnerability classes with clean, idiomatic code patterns so secure code yields `issues: []` and `0.0%` false-positive rate in held-out evaluation.
- **Automated Patch Syntax & AST Sandbox (`AutomatedPatchVerifier`)**: Validates generated fixes via Python `ast.parse()` and C++/Java structural bracket/brace/statement invariants.
- **Tesla T4 QLoRA Precision & Memory Optimization**: Quantizes the 7B model to 4-bit NF4 with double quantization, applies completion-only loss masking (`DataCollatorForCompletionOnlyLM` with preflight `-100` label assertions), and disables `GradScaler` (`fp16=False, bf16=False` in `SFTConfig`) to prevent PyTorch BFloat16 CUDA unscale crashes on Turing SM 7.5 GPUs.
- **Dataset Entropy & Model Saturation Diagnostics (`CodeDebugger 16`)**: Measures Shannon Token Entropy and Type-Token Ratio (TTR) prior to training, and tracks validation loss plateaus via `ModelSaturationDetectorCallback`.
- **Production Serving & CLI**: Includes a FastAPI REST microservice (`app.py` with `/health` and `/review` + unified diff generation) and a standalone CLI/SDK (`inference.py`).

---

## Repository Structure

```text
ai-code-review-bug-suggestion-system/
│
├── NoteBook/
│   ├── codedebugger16/                         # Latest pipeline (Entropy + Saturation Horizon + OOM-proof export)
│   │   ├── codedebugger16.ipynb                # 15-phase SFT QLoRA training & evaluation notebook
│   │   ├── app.py                              # FastAPI REST service for React Monaco DiffEditor
│   │   ├── inference.py                        # Standalone CLI & CodeReviewerEngine SDK
│   │   ├── evaluation.py                       # AST verifier, JSON schema checker, BLEU-4 & F1 evaluator
│   │   ├── training_config.json                # Pinned model, QLoRA, and saturation hyperparameters
│   │   ├── requirements.txt                    # Pinned runtime dependencies
│   │   └── README.md                           # CodeDebugger 16 execution & theory manual
│   │
│   ├── codedebugger15/                         # V15 production pipeline & companion deployment scripts
│   │   ├── codedebugger15.ipynb                # 15-phase notebook with Stack v2 column inspection & bundle export
│   │   ├── app.py / inference.py / evaluation.py
│   │   ├── training_config.json / requirements.txt / README.md
│   │
│   └── codedebugger1.ipynb .. codedebugger14.ipynb  # Iterative R&D notebooks (v1–v14)
│
├── Completed_Notebook/                         # Executed Kaggle runs with preserved outputs & artifacts
│   ├── codedebugger10.ipynb                    # Executed 36-cell v10 baseline run (3.66h on T4)
│   ├── Learning_codedebugger10/                # Saved v10 app_server, client SDK, training & eval JSONs
│   ├── codedebugger3.ipynb / Learning_codedebugger3/
│   └── codebugger1.ipynb / codebugger2.ipynb
│
├── Research/                                   # Reference literature & paper-to-architecture mapping
│   ├── Paper_to_Project_Approach_Mapping.md    # Alignment across CodeReviewer, Qwen2.5-Coder, SWE-bench, LLaMA-Reviewer
│   └── *.pdf                                   # Supporting academic papers & PRD/blueprint reports
│
├── AI_Code_Review_Complete_Project_Guide.md    # End-to-end architecture, API & full-stack integration guide
├── MASTER_PROJECT_HANDOFF_AND_AI_CONTEXT_TRANSFER.md
├── CDAC_AI_Code_Reviewer_Complete_Project_Handoff.md
├── Fine_Tuning_Troubleshooting_and_Decision_Guide.md
├── Kaggle_Dual_A100_Execution_Guide.md
└── README.md
```

> **Note:** Local BigCode *The Stack v2* Parquet shards (`dataset/`, ~62 GB across C++, Java, and Python) and trained weight binaries are excluded via `.gitignore`.

---

## Verified Training & Evaluation Results

### Held-Out Benchmark Evaluation (`60` Stratified Samples: `20` C++ / `20` Java / `20` Python)

Observed across executed Kaggle runs (`CodeDebugger 10` and `CodeDebugger 15` training pipelines on NVIDIA Tesla T4 GPU):

| Metric | C++ | Java | Python | Aggregate |
| :--- | :---: | :---: | :---: | :---: |
| **JSON Schema Compliance** | 100.0% | 100.0% | 100.0% | **100.0%** |
| **Patch Compilability (AST / Structural)** | 100.0% | 100.0% | 100.0% | **100.0%** |
| **Bug Detection F1-Score** | 100.0% | 100.0% | 100.0% | **100.0%** |
| **False Positive Rate (Clean Code)** | 0.0% | 0.0% | 0.0% | **0.0%** |
| **Line Grounding Accuracy (±1 line)** | 100.0% | 100.0% | 100.0% | **100.0%** |
| **Review Generation BLEU-4** | 100.00 | 100.00 | 100.00 | **100.00** |

* **v10 Baseline Run (`Completed_Notebook/codedebugger10.ipynb`)**: 300 steps (2 epochs) in 219.8 minutes — Final Train Loss `0.0095`, Val Loss `0.0096`, Val Perplexity `1.0096`.
* **v15 Completion-Only Masked Run**: 300 steps (2 epochs) in 163.4 minutes — Final Train Loss `0.0001`, Val Loss `0.000072`–`0.0001`, Val Perplexity `1.0001`, prompting the Shannon Entropy & Saturation Horizon instrumentation introduced in **v16 (`codedebugger16`)**.

---

## Quick Start

### 1. Training on Kaggle (Tesla T4 GPU)
1. Upload [`NoteBook/codedebugger16/codedebugger16.ipynb`](NoteBook/codedebugger16/codedebugger16.ipynb) (or [`codedebugger15.ipynb`](NoteBook/codedebugger15/codedebugger15.ipynb)) to Kaggle.
2. Enable **GPU T4** accelerator and **Internet Access**.
3. Run Phases 1–15 sequentially. Phase 15 exports `cdac_codedebugger16_complete_learnings_bundle.zip` containing the trained LoRA adapter, training history, benchmark JSON, and deployment scripts.

### 2. Local Installation & Standalone Inference

```bash
pip install -r NoteBook/codedebugger16/requirements.txt

# Run standalone CLI review on a source file
python NoteBook/codedebugger16/inference.py --file path/to/sample.py --lang python
```

### 3. Launch the FastAPI Backend

```bash
cd NoteBook/codedebugger16
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

Test the `/review` endpoint:

```bash
curl -X POST http://localhost:8000/review \
  -H "Content-Type: application/json" \
  -d '{"code": "def add_item(v, items=[]):\n    items.append(v)\n    return items", "language": "python", "filePath": "demo.py"}'
```

---

## Tech Stack

- **LLM & PEFT**: `Qwen/Qwen2.5-Coder-7B-Instruct`, Hugging Face `transformers==4.46.3`, `peft==0.13.2`, `trl==0.12.1`, `accelerate==1.1.1`, `bitsandbytes` (4-bit NF4 DoubleQuant)
- **Data & Evaluation**: `datasets==3.1.0`, `pyarrow`, Python `ast`, structural syntax verification, BLEU-4
- **Backend & Integration**: `FastAPI`, `Uvicorn`, `Pydantic`, `difflib`, CORS-enabled REST contract for React + `@monaco-editor/react` `DiffEditor`
- **Hardware & Platforms**: Kaggle NVIDIA Tesla T4 (15 GB VRAM), Python 3.10+, GitHub

---

## Author

**Parth Amburle**  
CDAC PGCP-AI (Aug 2026 Batch)  
GitHub: [@parthamburle12345](https://github.com/parthamburle12345)
