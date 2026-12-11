# Download the weights

[Back to the guide](README.md) · [Offline picker](index.html) · [SHA-256 list](SHA256SUMS)

Choose a model below. Each GGUF link opens its Hugging Face file page with the size, SHA-256 and **Download file** button. For a split build, download every numbered part to the same directory, then open part 1. Media projectors are optional for text. For native checkpoints keep the entire publisher package.

The commands below preview transfers using the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/main/en/guides/cli). Check the size and license, then remove `--dry-run` to download. They use the current main revision.

The SHA-256 list records the hashes shown on the 56 linked GGUF and projector pages on 12 December 2026. These are publisher or converter metadata. I did not download and hash the weights. For files saved with these commands, run `sha256sum --ignore-missing -c SHA256SUMS` from the parent directory on GNU/Linux. This skips missing files, so check every expected part is present. A changed upstream revision can change the digest. Native repositories are excluded.

## First choices

| Publisher model | Format | Size | Required downloads | Media projector |
| --- | --- | --- | --- | --- |
| [Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) | Q4_K_M | 1.28 GB | [GGUF](https://huggingface.co/unsloth/Qwen3.5-2B-GGUF/blob/main/Qwen3.5-2B-Q4_K_M.gguf) | [668 MB](https://huggingface.co/unsloth/Qwen3.5-2B-GGUF/blob/main/mmproj-F16.gguf) |
| [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | Q4_K_M | 2.74 GB | [GGUF](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/blob/main/Qwen3.5-4B-Q4_K_M.gguf) | [672 MB](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/blob/main/mmproj-F16.gguf) |
| [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) | Q4_K_M | 5.68 GB | [GGUF](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/blob/main/Qwen3.5-9B-Q4_K_M.gguf) | [918 MB](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/blob/main/mmproj-F16.gguf) |
| [gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it) | QAT Q4_0 | 6.98 GB | [GGUF](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/blob/main/gemma-4-12b-it-qat-q4_0.gguf) | [175 MB](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/blob/main/mmproj-gemma-4-12b-it-qat-q4_0.gguf) |
| [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | MXFP4 | 12.1 GB | [GGUF](https://huggingface.co/ggml-org/gpt-oss-20b-GGUF/blob/main/gpt-oss-20b-MXFP4.gguf) | — |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | UD-Q4_K_M | 16.6 GB | [GGUF](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/blob/main/Qwen3.8-27B-UD-Q4_K_M.gguf) | [928 MB](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/blob/main/mmproj-F16.gguf) |
| [gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it) | QAT Q4_0 | 17.7 GB | [GGUF](https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf/blob/main/gemma-4-31B_q4_0-it.gguf) | [1.2 GB](https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf/blob/main/gemma-4-31B-it-mmproj.gguf) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | UD-Q4_K_M | 35.2 GB | [Part 1](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf) · [Part 2](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00002-of-00002.gguf) | [899 MB](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/mmproj-F16.gguf) |
| [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | MXFP4 | 63.4 GB | [GGUF](https://huggingface.co/ggml-org/gpt-oss-120b-GGUF/blob/main/gpt-oss-120b-MXFP4.gguf) | — |

<details>
<summary>Qwen3.5-2B · preview the download</summary>

```sh
hf download unsloth/Qwen3.5-2B-GGUF Qwen3.5-2B-Q4_K_M.gguf --local-dir ./Qwen3.5-2B --dry-run
# Optional media projector
hf download unsloth/Qwen3.5-2B-GGUF mmproj-F16.gguf --local-dir ./Qwen3.5-2B --dry-run
```

</details>

<details>
<summary>Qwen3.5-4B · preview the download</summary>

```sh
hf download unsloth/Qwen3.5-4B-GGUF Qwen3.5-4B-Q4_K_M.gguf --local-dir ./Qwen3.5-4B --dry-run
# Optional media projector
hf download unsloth/Qwen3.5-4B-GGUF mmproj-F16.gguf --local-dir ./Qwen3.5-4B --dry-run
```

</details>

<details>
<summary>Qwen3.5-9B · preview the download</summary>

```sh
hf download unsloth/Qwen3.5-9B-GGUF Qwen3.5-9B-Q4_K_M.gguf --local-dir ./Qwen3.5-9B --dry-run
# Optional media projector
hf download unsloth/Qwen3.5-9B-GGUF mmproj-F16.gguf --local-dir ./Qwen3.5-9B --dry-run
```

</details>

<details>
<summary>gemma-4-12B-it · preview the download</summary>

```sh
hf download google/gemma-4-12B-it-qat-q4_0-gguf gemma-4-12b-it-qat-q4_0.gguf --local-dir ./gemma-4-12B-it --dry-run
# Optional media projector
hf download google/gemma-4-12B-it-qat-q4_0-gguf mmproj-gemma-4-12b-it-qat-q4_0.gguf --local-dir ./gemma-4-12B-it --dry-run
```

</details>

<details>
<summary>gpt-oss-20b · preview the download</summary>

```sh
hf download ggml-org/gpt-oss-20b-GGUF gpt-oss-20b-MXFP4.gguf --local-dir ./gpt-oss-20b --dry-run
```

</details>

<details>
<summary>Qwen3.8-27B · preview the download</summary>

```sh
hf download unsloth/Qwen3.8-27B-GGUF Qwen3.8-27B-UD-Q4_K_M.gguf --local-dir ./Qwen3.8-27B --dry-run
# Optional media projector
hf download unsloth/Qwen3.8-27B-GGUF mmproj-F16.gguf --local-dir ./Qwen3.8-27B --dry-run
```

</details>

<details>
<summary>gemma-4-31B-it · preview the download</summary>

```sh
hf download google/gemma-4-31B-it-qat-q4_0-gguf gemma-4-31B_q4_0-it.gguf --local-dir ./gemma-4-31B-it --dry-run
# Optional media projector
hf download google/gemma-4-31B-it-qat-q4_0-gguf gemma-4-31B-it-mmproj.gguf --local-dir ./gemma-4-31B-it --dry-run
```

</details>

<details>
<summary>Qwen4-35B-A3B · preview the download</summary>

```sh
hf download unsloth/Qwen4-35B-A3B-GGUF UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00002-of-00002.gguf --local-dir ./Qwen4-35B-A3B --dry-run
# Optional media projector
hf download unsloth/Qwen4-35B-A3B-GGUF mmproj-F16.gguf --local-dir ./Qwen4-35B-A3B --dry-run
```

</details>

<details>
<summary>gpt-oss-120b · preview the download</summary>

```sh
hf download ggml-org/gpt-oss-120b-GGUF gpt-oss-120b-MXFP4.gguf --local-dir ./gpt-oss-120b --dry-run
```

</details>

## Strong alternatives

| Publisher model | Format | Size | Required downloads | Media projector |
| --- | --- | --- | --- | --- |
| [Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B) | Q4_K_M | 533 MB | [GGUF](https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF/blob/main/Qwen3.5-0.8B-Q4_K_M.gguf) | [205 MB](https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF/blob/main/mmproj-F16.gguf) |
| [LFM2.5-1.2B-Instruct](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct) | Q4_K_M | 731 MB | [GGUF](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF/blob/main/LFM2.5-1.2B-Instruct-Q4_K_M.gguf) | — |
| [gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it) | QAT Q4_0 | 3.35 GB | [GGUF](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf/blob/main/gemma-4-E2B_q4_0-it.gguf) | [987 MB](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf/blob/main/gemma-4-E2B-it-mmproj.gguf) |
| [gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it) | QAT Q4_0 | 5.15 GB | [GGUF](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf/blob/main/gemma-4-E4B_q4_0-it.gguf) | [992 MB](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf/blob/main/gemma-4-E4B-it-mmproj.gguf) |
| [Ministral-3-8B-Instruct-2512](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | Q4_K_M | 5.2 GB | [GGUF](https://huggingface.co/unsloth/Ministral-3-8B-Instruct-2512-GGUF/blob/main/Ministral-3-8B-Instruct-2512-Q4_K_M.gguf) | [857 MB](https://huggingface.co/unsloth/Ministral-3-8B-Instruct-2512-GGUF/blob/main/mmproj-F16.gguf) |
| [gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it) | QAT Q4_0 | 14.4 GB | [GGUF](https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf/blob/main/gemma-4-26B_q4_0-it.gguf) | [1.19 GB](https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf/blob/main/gemma-4-26B-it-mmproj.gguf) |
| [Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | UD-Q4_K_M | 16.6 GB | [GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/blob/main/Inkling-2-Mini-UD-Q4_K_M.gguf) | [639 MB](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/blob/main/mmproj-F16.gguf) |
| [GLM-4.7-Flash](https://huggingface.co/zai-org/GLM-4.7-Flash) | Q4_K_M | 18.3 GB | [GGUF](https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF/blob/main/GLM-4.7-Flash-Q4_K_M.gguf) | — |
| [Mistral-Small-4-119B-2603](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | UD-Q4_K_M | 73.8 GB | [Part 1](https://huggingface.co/unsloth/Mistral-Small-4-119B-2603-GGUF/blob/main/UD-Q4_K_M/Mistral-Small-4-119B-2603-UD-Q4_K_M-00001-of-00003.gguf) · [Part 2](https://huggingface.co/unsloth/Mistral-Small-4-119B-2603-GGUF/blob/main/UD-Q4_K_M/Mistral-Small-4-119B-2603-UD-Q4_K_M-00002-of-00003.gguf) · [Part 3](https://huggingface.co/unsloth/Mistral-Small-4-119B-2603-GGUF/blob/main/UD-Q4_K_M/Mistral-Small-4-119B-2603-UD-Q4_K_M-00003-of-00003.gguf) | [857 MB](https://huggingface.co/unsloth/Mistral-Small-4-119B-2603-GGUF/blob/main/mmproj-F16.gguf) |
| [Qwen3.5-122B-A10B](https://huggingface.co/Qwen/Qwen3.5-122B-A10B) | Q4_K_M | 76.5 GB | [Part 1](https://huggingface.co/unsloth/Qwen3.5-122B-A10B-GGUF/blob/main/Q4_K_M/Qwen3.5-122B-A10B-Q4_K_M-00001-of-00003.gguf) · [Part 2](https://huggingface.co/unsloth/Qwen3.5-122B-A10B-GGUF/blob/main/Q4_K_M/Qwen3.5-122B-A10B-Q4_K_M-00002-of-00003.gguf) · [Part 3](https://huggingface.co/unsloth/Qwen3.5-122B-A10B-GGUF/blob/main/Q4_K_M/Qwen3.5-122B-A10B-Q4_K_M-00003-of-00003.gguf) | [909 MB](https://huggingface.co/unsloth/Qwen3.5-122B-A10B-GGUF/blob/main/mmproj-F16.gguf) |
| [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | UD-IQ4_XS | 93.7 GB | [Part 1](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/blob/main/UD-IQ4_XS/Qwen3.8-Flash-Next-UD-IQ4_XS-00001-of-00004.gguf) · [Part 2](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/blob/main/UD-IQ4_XS/Qwen3.8-Flash-Next-UD-IQ4_XS-00002-of-00004.gguf) · [Part 3](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/blob/main/UD-IQ4_XS/Qwen3.8-Flash-Next-UD-IQ4_XS-00003-of-00004.gguf) · [Part 4](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/blob/main/UD-IQ4_XS/Qwen3.8-Flash-Next-UD-IQ4_XS-00004-of-00004.gguf) | [904 MB](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/blob/main/mmproj-F16.gguf) |

<details>
<summary>Qwen3.5-0.8B · preview the download</summary>

```sh
hf download unsloth/Qwen3.5-0.8B-GGUF Qwen3.5-0.8B-Q4_K_M.gguf --local-dir ./Qwen3.5-0.8B --dry-run
# Optional media projector
hf download unsloth/Qwen3.5-0.8B-GGUF mmproj-F16.gguf --local-dir ./Qwen3.5-0.8B --dry-run
```

</details>

<details>
<summary>LFM2.5-1.2B-Instruct · preview the download</summary>

```sh
hf download LiquidAI/LFM2.5-1.2B-Instruct-GGUF LFM2.5-1.2B-Instruct-Q4_K_M.gguf --local-dir ./LFM2.5-1.2B-Instruct --dry-run
```

</details>

<details>
<summary>gemma-4-E2B-it · preview the download</summary>

```sh
hf download google/gemma-4-E2B-it-qat-q4_0-gguf gemma-4-E2B_q4_0-it.gguf --local-dir ./gemma-4-E2B-it --dry-run
# Optional media projector
hf download google/gemma-4-E2B-it-qat-q4_0-gguf gemma-4-E2B-it-mmproj.gguf --local-dir ./gemma-4-E2B-it --dry-run
```

</details>

<details>
<summary>gemma-4-E4B-it · preview the download</summary>

```sh
hf download google/gemma-4-E4B-it-qat-q4_0-gguf gemma-4-E4B_q4_0-it.gguf --local-dir ./gemma-4-E4B-it --dry-run
# Optional media projector
hf download google/gemma-4-E4B-it-qat-q4_0-gguf gemma-4-E4B-it-mmproj.gguf --local-dir ./gemma-4-E4B-it --dry-run
```

</details>

<details>
<summary>Ministral-3-8B-Instruct-2512 · preview the download</summary>

```sh
hf download unsloth/Ministral-3-8B-Instruct-2512-GGUF Ministral-3-8B-Instruct-2512-Q4_K_M.gguf --local-dir ./Ministral-3-8B-Instruct-2512 --dry-run
# Optional media projector
hf download unsloth/Ministral-3-8B-Instruct-2512-GGUF mmproj-F16.gguf --local-dir ./Ministral-3-8B-Instruct-2512 --dry-run
```

</details>

<details>
<summary>gemma-4-26B-A4B-it · preview the download</summary>

```sh
hf download google/gemma-4-26B-A4B-it-qat-q4_0-gguf gemma-4-26B_q4_0-it.gguf --local-dir ./gemma-4-26B-A4B-it --dry-run
# Optional media projector
hf download google/gemma-4-26B-A4B-it-qat-q4_0-gguf gemma-4-26B-it-mmproj.gguf --local-dir ./gemma-4-26B-A4B-it --dry-run
```

</details>

<details>
<summary>Inkling-2-Mini · preview the download</summary>

```sh
hf download unsloth/Inkling-2-Mini-GGUF Inkling-2-Mini-UD-Q4_K_M.gguf --local-dir ./Inkling-2-Mini --dry-run
# Optional media projector
hf download unsloth/Inkling-2-Mini-GGUF mmproj-F16.gguf --local-dir ./Inkling-2-Mini --dry-run
```

</details>

<details>
<summary>GLM-4.7-Flash · preview the download</summary>

```sh
hf download unsloth/GLM-4.7-Flash-GGUF GLM-4.7-Flash-Q4_K_M.gguf --local-dir ./GLM-4.7-Flash --dry-run
```

</details>

<details>
<summary>Mistral-Small-4-119B-2603 · preview the download</summary>

```sh
hf download unsloth/Mistral-Small-4-119B-2603-GGUF UD-Q4_K_M/Mistral-Small-4-119B-2603-UD-Q4_K_M-00001-of-00003.gguf UD-Q4_K_M/Mistral-Small-4-119B-2603-UD-Q4_K_M-00002-of-00003.gguf UD-Q4_K_M/Mistral-Small-4-119B-2603-UD-Q4_K_M-00003-of-00003.gguf --local-dir ./Mistral-Small-4-119B-2603 --dry-run
# Optional media projector
hf download unsloth/Mistral-Small-4-119B-2603-GGUF mmproj-F16.gguf --local-dir ./Mistral-Small-4-119B-2603 --dry-run
```

</details>

<details>
<summary>Qwen3.5-122B-A10B · preview the download</summary>

```sh
hf download unsloth/Qwen3.5-122B-A10B-GGUF Q4_K_M/Qwen3.5-122B-A10B-Q4_K_M-00001-of-00003.gguf Q4_K_M/Qwen3.5-122B-A10B-Q4_K_M-00002-of-00003.gguf Q4_K_M/Qwen3.5-122B-A10B-Q4_K_M-00003-of-00003.gguf --local-dir ./Qwen3.5-122B-A10B --dry-run
# Optional media projector
hf download unsloth/Qwen3.5-122B-A10B-GGUF mmproj-F16.gguf --local-dir ./Qwen3.5-122B-A10B --dry-run
```

</details>

<details>
<summary>Qwen3.8-Flash-Next · preview the download</summary>

```sh
hf download unsloth/Qwen3.8-Flash-Next-GGUF UD-IQ4_XS/Qwen3.8-Flash-Next-UD-IQ4_XS-00001-of-00004.gguf UD-IQ4_XS/Qwen3.8-Flash-Next-UD-IQ4_XS-00002-of-00004.gguf UD-IQ4_XS/Qwen3.8-Flash-Next-UD-IQ4_XS-00003-of-00004.gguf UD-IQ4_XS/Qwen3.8-Flash-Next-UD-IQ4_XS-00004-of-00004.gguf --local-dir ./Qwen3.8-Flash-Next --dry-run
# Optional media projector
hf download unsloth/Qwen3.8-Flash-Next-GGUF mmproj-F16.gguf --local-dir ./Qwen3.8-Flash-Next --dry-run
```

</details>

## Specialists

| Publisher model | Format | Size | Required downloads | Media projector |
| --- | --- | --- | --- | --- |
| [Qwen3-Coder-Next](https://huggingface.co/Qwen/Qwen3-Coder-Next) | Q4_K_M | 48.4 GB | [Part 1](https://huggingface.co/Qwen/Qwen3-Coder-Next-GGUF/blob/main/Qwen3-Coder-Next-Q4_K_M/Qwen3-Coder-Next-Q4_K_M-00001-of-00004.gguf) · [Part 2](https://huggingface.co/Qwen/Qwen3-Coder-Next-GGUF/blob/main/Qwen3-Coder-Next-Q4_K_M/Qwen3-Coder-Next-Q4_K_M-00002-of-00004.gguf) · [Part 3](https://huggingface.co/Qwen/Qwen3-Coder-Next-GGUF/blob/main/Qwen3-Coder-Next-Q4_K_M/Qwen3-Coder-Next-Q4_K_M-00003-of-00004.gguf) · [Part 4](https://huggingface.co/Qwen/Qwen3-Coder-Next-GGUF/blob/main/Qwen3-Coder-Next-Q4_K_M/Qwen3-Coder-Next-Q4_K_M-00004-of-00004.gguf) | — |
| [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | Q8_0 | 639 MB | [GGUF](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF/blob/main/Qwen3-Embedding-0.6B-Q8_0.gguf) | — |
| [Qwen3-Reranker-0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) | Safetensors | 1.21 GB | [Full package](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/main) | — |
| [whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) | Safetensors | 1.62 GB | [Full package](https://huggingface.co/openai/whisper-large-v3-turbo/tree/main) | — |
| [LightOnOCR-2-1B](https://huggingface.co/lightonai/LightOnOCR-2-1B) | Safetensors | 2.02 GB | [Full package](https://huggingface.co/lightonai/LightOnOCR-2-1B/tree/main) | — |
| [NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4) | NVFP4 | 21.6 GB | [Full package](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/tree/main) | — |

<details>
<summary>Qwen3-Coder-Next · preview the download</summary>

```sh
hf download Qwen/Qwen3-Coder-Next-GGUF Qwen3-Coder-Next-Q4_K_M/Qwen3-Coder-Next-Q4_K_M-00001-of-00004.gguf Qwen3-Coder-Next-Q4_K_M/Qwen3-Coder-Next-Q4_K_M-00002-of-00004.gguf Qwen3-Coder-Next-Q4_K_M/Qwen3-Coder-Next-Q4_K_M-00003-of-00004.gguf Qwen3-Coder-Next-Q4_K_M/Qwen3-Coder-Next-Q4_K_M-00004-of-00004.gguf --local-dir ./Qwen3-Coder-Next --dry-run
```

</details>

<details>
<summary>Qwen3-Embedding-0.6B · preview the download</summary>

```sh
hf download Qwen/Qwen3-Embedding-0.6B-GGUF Qwen3-Embedding-0.6B-Q8_0.gguf --local-dir ./Qwen3-Embedding-0.6B --dry-run
```

</details>

<details>
<summary>Qwen3-Reranker-0.6B · preview the download</summary>

```sh
hf download Qwen/Qwen3-Reranker-0.6B --local-dir ./Qwen3-Reranker-0.6B --dry-run
```

</details>

<details>
<summary>whisper-large-v3-turbo · preview the download</summary>

```sh
hf download openai/whisper-large-v3-turbo --local-dir ./whisper-large-v3-turbo --dry-run
```

</details>

<details>
<summary>LightOnOCR-2-1B · preview the download</summary>

```sh
hf download lightonai/LightOnOCR-2-1B --local-dir ./LightOnOCR-2-1B --dry-run
```

</details>

<details>
<summary>NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 · preview the download</summary>

```sh
hf download nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 --local-dir ./NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 --dry-run
```

</details>

## Large servers and clusters

| Publisher model | Format | Size | Required downloads | Media projector |
| --- | --- | --- | --- | --- |
| [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) | UD-Q4_K_XL | 200 GB | [Part 1](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF/blob/main/UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00001-of-00006.gguf) · [Part 2](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF/blob/main/UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00002-of-00006.gguf) · [Part 3](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF/blob/main/UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00003-of-00006.gguf) · [Part 4](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF/blob/main/UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00004-of-00006.gguf) · [Part 5](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF/blob/main/UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00005-of-00006.gguf) · [Part 6](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF/blob/main/UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00006-of-00006.gguf) | [1.13 GB](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF/blob/main/mmproj-F16.gguf) |
| [Hy4-flash-FP8](https://huggingface.co/tencent/Hy4-flash-FP8) | FP8 | 287 GB | [Full package](https://huggingface.co/tencent/Hy4-flash-FP8/tree/main) | — |
| [DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | Safetensors | 510 GB | [Full package](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/main) | — |
| [Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | MXFP4 | 1560 GB | [Full package](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main) | — |

<details>
<summary>GLM-5.3-Flash · preview the download</summary>

```sh
hf download unsloth/GLM-5.3-Flash-GGUF UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00001-of-00006.gguf UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00002-of-00006.gguf UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00003-of-00006.gguf UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00004-of-00006.gguf UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00005-of-00006.gguf UD-Q4_K_XL/GLM-5.3-Flash-UD-Q4_K_XL-00006-of-00006.gguf --local-dir ./GLM-5.3-Flash --dry-run
# Optional media projector
hf download unsloth/GLM-5.3-Flash-GGUF mmproj-F16.gguf --local-dir ./GLM-5.3-Flash --dry-run
```

</details>

<details>
<summary>Hy4-flash-FP8 · preview the download</summary>

```sh
hf download tencent/Hy4-flash-FP8 --local-dir ./Hy4-flash-FP8 --dry-run
```

</details>

<details>
<summary>DeepSeek-V4.1-Flash-1017 · preview the download</summary>

```sh
hf download deepseek-ai/DeepSeek-V4.1-Flash-1017 --local-dir ./DeepSeek-V4.1-Flash-1017 --dry-run
```

</details>

<details>
<summary>Kimi-K3.1-Pro · preview the download</summary>

```sh
hf download moonshotai/Kimi-K3.1-Pro --local-dir ./Kimi-K3.1-Pro --dry-run
```

</details>
