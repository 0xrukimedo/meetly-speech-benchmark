# Speed and estimated compute cost

Written by `python3 infra/cost.py` from [inputs.json](inputs.json).

- Timings: GPU time per second of speech on one NVIDIA L4 GPU, one clip at a time (no batching), as we measured it on 16-17 Dec 2026. The timing script needs the model weights, which are not released.
- GPU server: $0.75 an hour. Our assumed price of one cloud GPU server with an NVIDIA L4, on demand, in US dollars an hour. We do not name our hosting provider.
- The estimate counts compute only: no staff, storage, network, or idle servers beyond the stated share.

| System | GPU time per second of speech | Faster than real time | Est. compute cost per audio hour, GPU always busy | GPU busy a quarter of the time |
|---|---|---|---|---|
| Meetly v12 | 22.1 ms | 45x | $0.017 | $0.066 |
| Open model F | 93.8 ms | 11x | $0.070 | $0.281 |

Meetly v12 is 4.24 times as fast as open model F, one clip at a time. Batching may change both throughput and the ratio.

## Commercial list prices

List prices for complete speech services, read from each vendor's own pricing page. They include far more than compute, so they are not like-for-like with our compute-only estimate. Read on 2026-12-21.

| Service | Printed price | Per audio hour |
|---|---|---|
| [AssemblyAI Universal-2, pre-recorded](https://www.assemblyai.com/pricing) | $0.15/hr | $0.15 |
| [AssemblyAI STT-3.7, pre-recorded](https://www.assemblyai.com/pricing) | $0.21/hr | $0.21 |
| [AssemblyAI STT-3.7 Realtime, streaming](https://www.assemblyai.com/pricing) | $0.30/hr | $0.30 |
| [Deepgram Nova-3 Multilingual, pre-recorded, pay as you go](https://deepgram.com/pricing) | $0.0052 / min | $0.31 |
| [Deepgram Nova-3 Multilingual, streaming, pay as you go (promotion)](https://deepgram.com/pricing) | $0.35 (FAQ) | $0.35 |
| [Amazon Transcribe, batch (AWS's own US East example)](https://aws.amazon.com/transcribe/pricing/) | $0.006 per minute | $0.36 |
| [Amazon Transcribe, streaming (AWS's own US East example)](https://aws.amazon.com/transcribe/pricing/) | $0.01 per minute | $0.60 |
| Commercial cloud AI model A, in this benchmark | $0.0050 a minute | $0.30 |
| Commercial cloud AI model B, in this benchmark | $0.0032 a minute | $0.19 |
