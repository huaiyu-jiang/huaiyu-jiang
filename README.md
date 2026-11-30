### Hi, I'm Dan (Huaiyu Jiang) 👋

AI/ML Engineer at [AtlasCloud](https://www.atlascloud.ai). I work on making large models serve faster and cheaper: speculative decoding, attention kernels, disaggregated serving, and TPU bring-up.


**Merged open-source contributions**
- [sgl-project/sglang#53156](https://github.com/sgl-project/sglang/pull/53156): single-pass iHC post + pre + RMSNorm kernel for Hunyuan-v4 Flash on SM90 (~2× kernel, 5–6% end-to-end)
- [sgl-project/sglang-torchtpu#2458](https://github.com/sgl-project/sglang-torchtpu/pull/2458) (with #2456, #2457): MiniMax-H3 video generation on TPU, splash attention, fused QK RMSNorm + RoPE Pallas kernel, and all-to-all/attention overlap (60 s → 44 s per request)

**Kernel agent evaluation**: [kernel-agent-eval-public](https://github.com/huaiyu-jiang/kernel-agent-eval-public), KernelBench-Verified and FlashInfer-Bench results on H200

**Background**: M.S. Columbia University · B.S. UC Davis  · previously systematic investment research at Lucy Labs and research at Acadian Asset Management
