### Hi, I'm Dan (Huaiyu Jiang) 👋

AI/ML Engineer at [AtlasCloud](https://www.atlascloud.ai). I work on making large models serve faster and cheaper: speculative decoding, attention kernels, disaggregated serving, and TPU bring-up.


**Merged PRs**
- [sgl-project/sglang#53156](https://github.com/sgl-project/sglang/pull/53156): single-pass iHC post + pre + RMSNorm kernel for Hunyuan-v4 Flash on SM90 (~2× kernel, 5–6% end-to-end)
- sgl-project/sglang-torchtpu, MiniMax-H3 video generation on TPU, 3 stacked PRs (60 s → 44 s per request):
  - [#2458](https://github.com/sgl-project/sglang-torchtpu/pull/2458): hide the Ulysses all-to-alls behind attention
  - [#2456](https://github.com/sgl-project/sglang-torchtpu/pull/2456): splash-attn live-length kernel without the per-chunk running max
  - [#2457](https://github.com/sgl-project/sglang-torchtpu/pull/2457): fused QK RMSNorm + RoPE Pallas kernel
  

**Background**: M.S. Columbia University · B.S. UC Davis  · previously systematic investment research at Lucy Labs and research at Acadian Asset Management
