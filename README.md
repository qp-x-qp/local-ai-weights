# Local AI Weights

**If your internet went down tonight, which model could you still run tomorrow?**

Start with one model that fits your machine. Give it a real task, disconnect, restart the app and try again. Then add something it cannot do, like transcribing a recording or searching your files.

**12 December 2026** · 30 picks · [First downloads](#what-to-download-first) · [Full list](#all-30-picks) · [Offline checklist](#make-a-backup-you-can-actually-use) · [US proposals](#what-the-us-proposals-say)

**[Download weights and see exact files](DOWNLOADS.md)** · [GGUF checksums](SHA256SUMS) · [One-page chart](local-ai-guide.png)

**Try the [offline picker](index.html)** by saving the HTML file with GitHub’s “Download raw file” button and opening it in a browser. Choose GPU memory or total system memory, filter by task and export a shortlist with filenames and download commands. It works without an account or a network connection. [Browse the CSV](models.csv) if you prefer a spreadsheet.

## What to download first

The columns below are two different ways to run **one model at a time**. Use the GPU column for a dedicated card. Use the system column for CPU inference, Apple silicon or shared memory. Start with the smallest model that does your job well. The two memory columns are alternatives, so there is no need to add them together.

<!-- start:short -->

| GPU | System | Start with | File size | Best use |
| --- | --- | --- | --- | --- |
| 2 GB | 4 GB | [LFM2.5-1.2B-Instruct](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct) | 731 MB · [Q4_K_M](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF/tree/main) | Extract fields from short text |
| 3 GB | 8 GB | [Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) | 1.28 GB · [Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-2B-GGUF/tree/main) | Short chats on a laptop |
| 4 GB | 8 GB | [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | 2.74 GB · [Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/main) | Summarize notes and forms |
| 8 GB | 12 GB | [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) | 5.68 GB · [Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/main) | Everyday writing and quick code edits |
| 12 GB | 16 GB | [gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it) | 6.98 GB · [QAT Q4_0](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/main) | Multilingual chat, images and short audio |
| 16 GB | 24 GB | [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | 12.1 GB · [MXFP4](https://huggingface.co/ggml-org/gpt-oss-20b-GGUF/tree/main) | Text reasoning and tools |
| 20 GB | 24 GB | [gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it) | 14.4 GB · [QAT Q4_0](https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf/tree/main) | Fast multilingual chat |
| 24 GB | 32 GB | [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | 16.6 GB · [UD-Q4_K_M](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/tree/main) | Code review and reasoning |
| 24 GB | 32 GB | [gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it) | 17.7 GB · [QAT Q4_0](https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf/tree/main) | Translation and document review |
| 48 GB | 64 GB | [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 35.2 GB · [UD-Q4_K_M](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-Q4_K_M) | Longer coding and tool sessions |
| 64 GB | 64 GB | [Qwen3-Coder-Next](https://huggingface.co/Qwen/Qwen3-Coder-Next) | 48.4 GB · [Q4_K_M](https://huggingface.co/Qwen/Qwen3-Coder-Next-GGUF/tree/main/Qwen3-Coder-Next-Q4_K_M) | Dedicated coding assistant |
| 80 GB | 96 GB | [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | 63.4 GB · [MXFP4](https://huggingface.co/ggml-org/gpt-oss-120b-GGUF/tree/main) | Large text reasoning model |
| 96 GB | 128 GB | [Mistral-Small-4-119B-2603](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | 73.8 GB · [UD-Q4_K_M](https://huggingface.co/unsloth/Mistral-Small-4-119B-2603-GGUF/tree/main/UD-Q4_K_M) | Multilingual reasoning with vision |
| 112 GB | 128 GB | [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | 93.7 GB · [UD-IQ4_XS](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/tree/main/UD-IQ4_XS) | Long coding tasks on a larger machine |
| 256 GB | 256 GB | [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) | 200 GB · [UD-Q4_K_XL](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF/tree/main/UD-Q4_K_XL) | Large multimodal coding projects |

<!-- end:short -->

**On a 6 GB GPU**, Qwen3.5-4B leaves breathing room for longer inputs. For a different multilingual model try Gemma 4 E2B, starting with text.

**Why two picks at 24 GB?** Start with Qwen3.8-27B for repository work and diagrams. Choose Gemma 4 31B for multilingual writing and translation. For most people, one is enough. A 32 GB GPU can also use those models with more context.

**If you have 128 GB of shared memory**, try gpt-oss-120b for text reasoning or Qwen4 for interactive coding. For a bigger multilingual model with vision, compare Mistral Small 4 and Qwen3.5-122B-A10B on the same document. Qwen3.8-Flash-Next is an interesting stretch pick with a different license.

### Three useful archives

Disk totals count the selected downloads, including any projector named below. Run one model at a time. Allow extra space for software, caches, indexes and backups.

<!-- start:packs -->

| Use | Files | Disk |
| --- | --- | --- |
| Small laptop | [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B), [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | ~3.38 GB |
| Notes and meetings | [gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it) + projector, [whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo), [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B), [Qwen3-Reranker-0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) | ~10.62 GB |
| Code and scanned documents | [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) + projector, [LightOnOCR-2-1B](https://huggingface.co/lightonai/LightOnOCR-2-1B), [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B), [Qwen3-Reranker-0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) | ~21.40 GB |

<!-- end:packs -->

## How to read the numbers

- **File size** comes from the linked Hugging Face file listing, rounded in decimal GB. For GGUF, only the chosen model file or shard set is counted. Optional media projectors are separate. For native packages the figure covers the listed repository including supporting files.
- **GPU** is a suggested dedicated VRAM budget for keeping the model resident. **System** is a suggested total RAM or unified memory budget, including room for a light OS. A dash means this guide makes no CPU or unified-memory recommendation for that package. A supported GPU backend can still work on a unified machine such as GB10.
- **These are planning estimates.** Assume one user, a modest 2K–4K text context, small batches and no other model loaded. The budgets round up for runtime buffers and attention cache, with more space for the OS on shared systems. Media, long context, large batches and simultaneous requests can need considerably more. For specialists, assume one page, one audio chunk or a few short passages at a time. Server figures are aggregate memory targets. Per-device fit, interconnect and supported sharding still matter.
- **Memory and speed are separate.** A CPU may fit a model and still answer slowly. Offloading layers to system RAM can help a smaller GPU at a speed cost. Adding RAM to VRAM does not predict performance. Check the actual free memory on your device, especially on phones.
- **Active parameters predict only part of the work.** A mixture-of-experts model uses a subset of its weights for each token. You still need the other experts and sometimes large embedding tables. The [35B Qwen4 model card](https://huggingface.co/Qwen/Qwen4-35B-A3B) lists an additional 20B in n-gram embeddings and a 2B prediction module. The chosen [two-file download](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-Q4_K_M) is 35.2 GB. [Unsloth also supports offloading the embedding table](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF). That can lower the resident memory requirement.
- **Format matters.** Q4 is a useful starting point for GGUF. QAT means the model was trained for quantization. MXFP4 and NVFP4 require compatible software. A 4-bit conversion does not preserve every capability equally. Try a higher precision if small changes in code or math matter.

## All 30 picks

The ranking favors everyday usefulness, downloadable files, distinct capabilities and reasonable memory needs. The cards describe the publishers’ claims. I checked file listings and license labels, and estimated the memory budgets. I have not benchmarked each build or tested every platform.

**Model names** open publisher pages. **Format links** open the exact file listing. Google, Qwen and Liquid AI supply some of their own GGUFs. Unsloth and ggml-org supply third-party conversions, identified in the listings. Native packages are useful for supported servers or further conversion.

<!-- start:all -->

### First choices

| Model | Download | GPU | System | Why keep it | License |
| --- | --- | --- | --- | --- | --- |
| [Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) | [Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-2B-GGUF/tree/main) · 1.28 GB | 3 GB | 8 GB | A small offline assistant for short rewrites, classification and quick translations. Try this first on an 8 GB laptop. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | [Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/main) · 2.74 GB | 4 GB | 8 GB | A good first download for a 4 GB GPU. It can summarize notes and extract fields from short documents. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) | [Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/main) · 5.68 GB | 8 GB | 12 GB | My everyday pick for an 8 GB card. Useful for writing, multilingual chat, small code edits and screenshots. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it) | [QAT Q4_0](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/main) · 6.98 GB | 12 GB | 16 GB | My first multilingual pick for a 16 GB laptop. It can read screenshots and handle short audio clips in supported runtimes. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | [MXFP4](https://huggingface.co/ggml-org/gpt-oss-20b-GGUF/tree/main) · 12.1 GB | 16 GB | 24 GB | My first text reasoning model for a 16 GB GPU. It can call tools and vary its reasoning effort for quick or difficult questions. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | [UD-Q4_K_M](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/tree/main) · 16.6 GB | 24 GB | 32 GB | My first 24 GB download for debugging, code review and reasoning over diagrams. The dense model can turn thinking off for short edits. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it) | [QAT Q4_0](https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf/tree/main) · 17.7 GB | 24 GB | 32 GB | My 24 GB alternative for translation, editing prose and comparing documents. A different model family is useful for a second opinion. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | [UD-Q4_K_M](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-Q4_K_M) · 35.2 GB · 2 parts | 48 GB | 64 GB | My pick for extended coding and tool use. Only 3B parameters activate per token in the language backbone, which helps with repeated edits. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | [MXFP4](https://huggingface.co/ggml-org/gpt-oss-120b-GGUF/tree/main) · 63.4 GB | 80 GB | 96 GB | My large text reasoning pick for longer analysis, math and structured tool calls. It leaves useful context space on a 96 GB machine. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |

### Strong alternatives

| Model | Download | GPU | System | Why keep it | License |
| --- | --- | --- | --- | --- | --- |
| [Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B) | [Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF/tree/main) · 533 MB | 2 GB | 4 GB | A tiny fallback for routing a request, returning a tag or rewriting a sentence on limited hardware. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [LFM2.5-1.2B-Instruct](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct) | [Q4_K_M](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF/tree/main) · 731 MB | 2 GB | 4 GB | A CPU-friendly text model for extracting fields, routing queries and answering from a short supplied passage. | [LFM 1.0](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF/blob/main/LICENSE) |
| [gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it) | [QAT Q4_0](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf/tree/main) · 3.35 GB | 6 GB | 8 GB | A small alternative for portable devices. Useful for short voice notes and picture questions when the backend supports both. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it) | [QAT Q4_0](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf/tree/main) · 5.15 GB | 8 GB | 12 GB | A step up from E2B for multilingual prompts and short mixed-media tasks on compact hardware. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [Ministral-3-8B-Instruct-2512](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | [Q4_K_M](https://huggingface.co/unsloth/Ministral-3-8B-Instruct-2512-GGUF/tree/main) · 5.2 GB | 8 GB | 12 GB | A small alternative for assistants that need consistent JSON, function calls or a specific writing style. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it) | [QAT Q4_0](https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf/tree/main) · 14.4 GB | 20 GB | 24 GB | A responsive multilingual alternative to the dense 31B for interactive chat. Only about 4B parameters activate per token. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | [UD-Q4_K_M](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/tree/main) · 16.6 GB | 24 GB | 32 GB | A 26.4B multimodal alternative for tool calls, code and retrieval. Its repeated layers offer an independent check on Qwen answers. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [GLM-4.7-Flash](https://huggingface.co/zai-org/GLM-4.7-Flash) | [Q4_K_M](https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF/tree/main) · 18.3 GB | 24 GB | 32 GB | A 30B model with 3B active for multi-turn coding and tool use. Keep it if it handles your own tasks better than the dense alternatives. | [MIT](https://opensource.org/license/mit) |
| [Mistral-Small-4-119B-2603](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | [UD-Q4_K_M](https://huggingface.co/unsloth/Mistral-Small-4-119B-2603-GGUF/tree/main/UD-Q4_K_M) · 73.8 GB · 3 parts | 96 GB | 128 GB | A large multilingual assistant that can switch between quick answers and deeper reasoning while working with code and images. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [Qwen3.5-122B-A10B](https://huggingface.co/Qwen/Qwen3.5-122B-A10B) | [Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-122B-A10B-GGUF/tree/main/Q4_K_M) · 76.5 GB · 3 parts | 96 GB | 128 GB | A large Apache-licensed choice for multilingual writing, visual document analysis and reasoning on a workstation. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | [UD-IQ4_XS](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/tree/main/UD-IQ4_XS) · 93.7 GB · 4 parts | 112 GB | 128 GB | A higher-capacity option for long coding sessions. The language backbone has 125B parameters with 6B active, plus large embedding tables. | [Qwen Community 1.0](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE) |

### Specialists

| Model | Download | GPU | System | Why keep it | License |
| --- | --- | --- | --- | --- | --- |
| [Qwen3-Coder-Next](https://huggingface.co/Qwen/Qwen3-Coder-Next) | [Q4_K_M](https://huggingface.co/Qwen/Qwen3-Coder-Next-GGUF/tree/main/Qwen3-Coder-Next-Q4_K_M) · 48.4 GB · 4 parts | 64 GB | 64 GB | My dedicated coding pick for a 64 GB system. Designed for repository edits, running tests and recovery after failures. 80B total, 3B active. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | [Q8_0](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF/tree/main) · 639 MB | 2 GB | 4 GB | Build a private semantic index over notes, documents or code. The 639 MB file adds a capability that another chat model cannot replace. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [Qwen3-Reranker-0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) | [Safetensors](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/main) · 1.21 GB | 3 GB | 8 GB | Reorder a shortlist of search hits before passing them to a chat model. Especially useful when several documents use similar terms. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) | [Safetensors](https://huggingface.co/openai/whisper-large-v3-turbo/tree/main) · 1.62 GB | 6 GB | 12 GB | Transcribe interviews, meetings and lectures locally. A dedicated speech model is useful even if your main chat model accepts audio. | [MIT](https://opensource.org/license/mit) |
| [LightOnOCR-2-1B](https://huggingface.co/lightonai/LightOnOCR-2-1B) | [Safetensors](https://huggingface.co/lightonai/LightOnOCR-2-1B/tree/main) · 2.02 GB | 6 GB | 12 GB | Recover reading order, text and equations from scans for a searchable archive. Run this before embedding documents. | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4) | [NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/tree/main) · 21.6 GB | 32 GB | — | An NVIDIA-specific choice for repeated tool calls, subagents and experiments with speculative decoding. 30B total, 3B active. | [OpenMDW 1.1](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/LICENSE) |

### Large servers and clusters

| Model | Download | GPU | System | Why keep it | License |
| --- | --- | --- | --- | --- | --- |
| [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) | [UD-Q4_K_XL](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF/tree/main/UD-Q4_K_XL) · 200 GB · 6 parts | 256 GB | 256 GB | My first large-server choice for code, tool use and visual reasoning. The 320B model uses 18B active parameters. | [MIT](https://opensource.org/license/mit) |
| [Hy4-flash-FP8](https://huggingface.co/tencent/Hy4-flash-FP8) | [FP8](https://huggingface.co/tencent/Hy4-flash-FP8/tree/main) · 287 GB | 384 GB | — | A 220B multimodal model for processing long documents and working across screenshots. About 12B parameters are active per token. | [Tencent Hy 1.0](https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE) |
| [DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | [Safetensors](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/main) · 510 GB | 640 GB | — | A large multimodal reasoning and coding checkpoint with compressed attention state. The October update targets shorter answers and better tool use. | [MIT](https://opensource.org/license/mit) |
| [Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | [MXFP4](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main) · 1560 GB | 2048 GB | — | A 2.8T model with 104B active for complex multimodal projects, research and long tool sequences. Only worth archiving with a realistic serving plan. | [Kimi K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE) |

<!-- end:all -->

### Community favorites worth keeping

In [December’s local setup discussion](https://www.reddit.com/r/LocalLLaMA/comments/1yhierz/what_local_models_do_you_currently_use_december/), a [year-end favorites thread](https://www.reddit.com/r/LocalLLaMA/comments/1ybp2ih/whats_your_favorite_local_model_of_2026/) and an [archiving discussion](https://www.reddit.com/r/LocalLLaMA/comments/1xuthme/if_open_weights_dry_up_what_are_you_archiving/), a few familiar picks keep appearing. These are anecdotes from users with different hardware and tasks.

- **Qwen3.5-9B** stays useful because it fits common cards and leaves room for other applications on larger systems.
- **gpt-oss-20b** is an efficient local reasoner. Keep the Harmony formatting with it.
- **Gemma 4 26B A4B** is a popular interactive choice. **31B** is worth trying for translation and proofreading.
- **Qwen3.8-27B** is a common coding pick. Some users still prefer **Flash-Next** on larger machines. [One comparison](https://www.reddit.com/r/LocalLLM/comments/1yfa8bu/im_sticking_with_flash_next_for_now/) explains why it can be worth testing both generations.

## Make a backup you can actually use

1. **Choose one build.** For a GGUF runtime like [llama.cpp](https://github.com/ggml-org/llama.cpp), select the exact file in the picker. Avoid cloning a conversion repository with every precision. To fine-tune or create future conversions, consider keeping the original publisher checkpoint too. For comparison, the original [Qwen3.8-27B repository](https://huggingface.co/Qwen/Qwen3.8-27B/tree/main) is about 55.6 GB versus 16.6 GB for the selected GGUF.
2. **Preview the transfer.** Install the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/main/en/guides/cli). The example below lists files and bytes. Remove `--dry-run` to fetch them after reviewing the result. Use `--revision` with a full commit hash to reproduce a specific snapshot. Access conditions and file names can change.
3. **Keep the supporting files.** Save the publisher’s license and model card plus the conversion notes and commit IDs. For native checkpoints, keep the tokenizer, configuration, processor, templates, index and every shard. For a split GGUF, put all numbered parts together and open the first one. For image or audio GGUF inputs get the matching [multimodal projector](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal.md) from the conversion repository. The picker has the exact filename. A draft model for speculative decoding is usually optional.
4. **Verify and rehearse.** Compare the file’s SHA-256 with the publisher’s file metadata when available. Save your own checksums to detect later corruption. Keep a compatible runtime installer, version, dependencies and a known-working launch configuration. Disconnect, restart, reload from disk and retry a real prompt. Test an image or audio clip too if that matters. Retain a second copy on another drive.

```sh
hf download unsloth/Qwen3.5-9B-GGUF Qwen3.5-9B-Q4_K_M.gguf --local-dir ./qwen-9b --dry-run
```

For a small personal test, ask the model to modify a function and run its tests, translate a paragraph containing names and dates, or extract invoice totals from a scan. Record any errors, time to first answer and peak memory. A model that gets your recurring task right offline earns its disk space.

## License notes

Open weights let you obtain model parameters. Training code, data and commercial rights vary. The publisher license and any relevant conversion terms govern each use. Check the version shipped with your chosen files before redistributing, fine-tuning or hosting.

- **[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)** allows commercial use. Redistribution carries license, notice and change-marking obligations. **[MIT](https://opensource.org/license/mit)** requires preserving copyright and permission notices in copies or substantial portions.
- **[LFM Open License 1.0](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF/blob/main/LICENSE)** sets a $10 million annual revenue threshold for commercial use. Check the terms if your organization is near or above it.
- **[Qwen Community 1.0](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE)** covers Flash-Next. Businesses offering model services or standalone AI coding or office assistants, including certain affiliates, can need a separate commercial license. There is a narrow internal-use exception and large-scale attribution applies. Qwen3.8-27B and Qwen4-35B-A3B use Apache 2.0.
- **[OpenMDW 1.1](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/LICENSE)** requires inclusion of the agreement and applicable notices when distributing model materials.
- **[Tencent Hy 1.0](https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE)** has additional licensing requirements for model-service businesses above $50 million in aggregate worldwide gross revenue over any consecutive 12 months or for relevant products above 100 million monthly active users. Check its internal-use exception.
- **[Kimi K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE)** has special terms for commercial use by model-service businesses and affiliates above $20 million combined revenue over any consecutive 12 months. Separate product attribution rules and exceptions apply.

## What the US proposals say

**Status checked 12 December 2026.** These proposals establish no current blanket download ban or cutoff date. The list ranks useful models without predicting which files a future rule might cover.

| Proposal | What it would change |
| --- | --- |
| [SAFE AI Act discussion draft](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf), released [2 December](https://sarajacobs.house.gov/news/press-releases/reps-sara-jacobs-celeste-maloy-don-beyer-release-discussion-draft-text-of-bold-bipartisan-ai-safety-legislation) | Section 202(g) addresses evaluations and safeguards when covered developers release frontier weights. Restrictions would depend on capabilities in covered risk areas. |
| [TRACE Act](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools) · [H.R. 11301](https://legilist.com/bill/119/hr/11301), introduced 9 December | The [sponsor’s text](https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf) would require covered platforms to collect registration information for certain uploads and downloads involving a foreign entity of concern or derived models. Commerce would set parameter thresholds. The draft also provides for designations and certain declared uses. |
| [S. 5576](https://www.govinfo.gov/app/details/BILLS-119s5576is), introduced 29 September | [Section 3(f)](https://www.govinfo.gov/content/pkg/BILLS-119s5576is/xhtml/BILLS-119s5576is.html) would require developers to give a proposed federal board access to frontier models at least 45 days before introducing them into interstate or foreign commerce. |

Check current texts for changes and follow applicable laws and platform terms. This is a dated technical guide.

## Share the quick reference

[Download the one-page comparison](local-ai-guide.png) of ten local models. The table above has the exact builds and links.

## Corrections and updates

To suggest a change, include a publisher card, a public file listing for one precise build, the license and your test conditions. For measurements, report the device, runtime version, context, batch size, peak memory and whether layers were offloaded. Edit [models.csv](models.csv), update [SHA256SUMS](SHA256SUMS) from the matching GGUF file pages and run `python3 build.py` to refresh the tables and embedded picker data. Keep model weights, credentials and private prompts out of pull requests.
