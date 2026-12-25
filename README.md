# Meetly speech benchmark, December 2026

[Meetly](https://meetly.technology) turns conversations into notes, decisions and follow-ups, in the languages people actually speak, often mixed in one sentence. This repository measures **Meetly v12**, our newest speech-recognition model, on public test sets, next to two open models and two commercial cloud AI models. It also estimates what v12 costs to run, under stated assumptions.

The outputs of each system on each test set it was run on are in [results/outputs](results/outputs), with the scorer and a list of the public clips. Anyone can score the outputs again and get the same numbers. The model weights are not released, so the outputs themselves cannot be regenerated from this repository.

© 2026 Dictum Technologies Private Limited. Meetly is a product of Dictum Technologies Private Limited.

## Results at a glance

### 1. Mixed Hindi-English: fewer word errors than both commercial cloud AI models tested

300 clips from the MUCS 2021 Hindi-English test set, 34 minutes. Lower is better.

| System | Word errors | Either alphabet\* | Either alphabet, clip edges ignored\* | English reference words written in English letters |
|---|---|---|---|---|
| **Meetly v12**, English in English letters | **47.1%** | **40.3%** | **23.5%** | **682 of 946** |
| Commercial cloud AI model A | 54.0% | 41.6% | 26.7% | 206 of 946 |
| Commercial cloud AI model B | 55.2% | 42.1% | 27.6% | 133 of 946 |
| Open model F, English in English letters | 46.2% | 39.6% | 23.1% | 693 of 946 |

\* Exploratory counts, defined after we had seen the cloud models' results. Word errors is the main measure. All three are shown so that none is picked to suit us.

Paired 95% ranges on the same clips, other system minus Meetly v12, in points. Above zero means v12 made fewer errors; a range that includes zero means no clear difference was found.

| | Word errors | Either alphabet\* | Either alphabet, clip edges ignored\* |
|---|---|---|---|
| Cloud model A | +3.9 to +9.8: **v12 fewer errors** | -0.8 to +2.9: no clear difference | +2.1 to +4.4: **v12 fewer errors** |
| Cloud model B | +4.9 to +11.2: **v12 fewer errors** | -0.3 to +3.7: no clear difference | +2.9 to +5.5: **v12 fewer errors** |
| Open model F | -1.6 to -0.1: F fewer errors | -1.5 to -0.03: F fewer errors | -0.9 to +0.1: no clear difference |

The last column of the first table counts the English words of each reference that appear in English letters in the output, ignoring order. v12 writes English words in English letters: 682 of 946, against 206 and 133 for the two cloud models.

### 2. Hindi, Bengali and English: 0.6 to 2.5 points behind the open models

Word errors, lower is better.

| Test set | Clips | Meetly v12 | Open model F | Open model C |
|---|---|---|---|---|
| Hindi, read speech (FLEURS) | 418 | 11.5% | 10.9% | 10.4% |
| Hindi, read speech (Kathbath) | 300 | 12.4% | 11.7% | 11.1% |
| Hindi, phone-in radio (Gramvaani) | 300 | 21.8% | 19.5% | 19.4% |
| Bengali, read speech (FLEURS) | 300 | 16.2% | 15.0% | 13.7% |
| English, read speech (FLEURS) | 40 | 9.8%† | 7.4%† | 9.1% |

On every Hindi and Bengali set, both open models made fewer errors than v12, and the paired ranges exclude zero. On English, the paired ranges include zero, so no clear difference was found: open model F with English in English letters, -4.9 to 0.0 points; open model C, -3.4 to +2.5.

† **Which output mode is scored.** v12 and open model F can write English words in English letters. Hindi and Bengali references are written almost entirely in Indian letters, so those sets score the Indian-letter mode. English and mixed Hindi-English references write English in English letters, so those sets score the English-letter mode. For Hindi, Bengali and mixed Hindi-English, our test plan fixed this before any results; English follows the same rule. [results/scores.md](results/scores.md) has every system and mode that was run.

### 3. Infrastructure: 4.2 times as fast as open model F

| | GPU time per second of speech | Faster than real time | Estimated compute cost per audio hour |
|---|---|---|---|
| **Meetly v12** | **22.1 ms** | **45x** | **$0.017 to $0.066** |
| Open model F | 93.8 ms | 11x | $0.070 to $0.28 |
| Commercial speech services, list prices | | | $0.15 to $0.60 |

- **Timings** are our measurement on one NVIDIA L4 GPU, one clip at a time.
- **Cost** is an estimate from those timings and an assumed $0.75 an hour for a cloud server with that GPU. It assumes the GPU is busy all the time, or a quarter of the time, and counts compute only.
- **Commercial prices** are for complete services, which include much more than compute, so they are not like-for-like.
- Assumptions and links to the public commercial prices: [infra/cost.md](infra/cost.md).

## What we report about the model

These statements come from us. The files in this repository cannot confirm them.

- **Training data.** v12 was trained on public speech only. It never heard customer audio, and none of its training labels came from a service whose terms forbid that use.
- **Languages.** v12 was taught Hindi, Bengali and English only. It is not meant for other languages yet.
- **Where it runs.** It is built to run on our own servers in India, with no per-minute fee to a speech vendor.

## The systems

| Name here | What it is |
|---|---|
| Meetly v12 | Our model, December 2026. Two output modes: Indian letters, or English words in English letters. |
| Open model F | A public open-weights Indian speech model released in 2026, which can write English words in English letters. |
| Open model C | The same family, Indian letters only. |
| Commercial cloud AI models A and B | Two versions of a large commercial AI model, sent the same mixed Hindi-English clips through its paid API in December 2026. |

We do not name the models and services we compare against. Their outputs are in this repository so that the scoring can be checked. Their settings and prompts are not.

## How the scoring works

- **Clean-up**, the same for every system and reference:
  - Unicode NFC
  - zero-width joiners removed
  - Devanagari, Bengali and Tamil digits turned into 0-9
  - punctuation removed, the Indian full stop (।) included; apostrophes inside words are kept
  - lower case and single spaces

  See [tools/common.py](tools/common.py).
- **Word errors**: word-level edit distance summed over all clips of a set, divided by the number of reference words.
- **Letter errors**: the same on the characters of the cleaned text, spaces included.
- **Either alphabet\*** (mixed Hindi-English only): an English-letter word and a Hindi-letter word count as the same word when their consonant signatures are identical and not empty (meeting / मीटिंग). Vowels are ignored, so this is approximate. See [tools/fair.py](tools/fair.py).
- **Clip edges ignored\*** (mixed Hindi-English only): the error count is taken against the best-matching stretch of the output, so words before the first reference word or after the last one cost nothing. It allows for audio that runs past the start or end of the reference text, which we saw in the MUCS clips. It also forgives invented words at the edges.
- **English reference words written in English letters**: for each clip, how many of the reference's English-letter words appear in the output in English letters, each counted at most as often as it appears, ignoring order.
- **95% ranges**: 10,000 bootstrap draws, seed 7. Clips that share a reference sentence are drawn together as one group: FLEURS repeats sentences across speakers. Paired ranges use the same draws for both systems. Ranges are not adjusted for the number of comparisons.

Every system, set and measure: [results/scores.md](results/scores.md) and [results/scores.json](results/scores.json).

## Limits

- Meetly v12 and both open models were told the main language of each clip: Hindi for the mixed Hindi-English set. The commercial cloud AI models were not. Their instructions said that the speaker may mix Bengali, Hindi and English, and asked for English words in English letters. This may have helped v12 and the open models. These scores do not measure how well a system recognises the language by itself.
- The two exploratory counts were defined after we had seen the cloud models' results.
- These public test sets are old. Any of these models may have heard them in training. We know of no independent check of that.
- v12 learned partly from the MUCS 2021 training part, which we report is separate from the test part used here. This repository holds no training list to check that against.
- English is 40 clips, too few for small differences. We chose those 40 FLEURS clips for an earlier test. The other sets were drawn at random with a fixed seed: all 418 FLEURS Hindi clips, and 300 from each of the others. The chosen rows are listed in [data/clips.jsonl](data/clips.jsonl).
- Seven clips are longer than 28 seconds, up to 41.6 seconds. Each was cut into pieces: at each cut, the quietest 50 milliseconds within the 8 seconds before the 28-second mark. Every system run on such a clip was given the same pieces, and its texts for the pieces were joined. The cut points are not published.
- The timings were taken one clip at a time. Batching may change both throughput and the speed ratio.
- The costs are estimates, as described under Infrastructure above.

## Check it yourself

You need Python 3.10 or later and [uv](https://docs.astral.sh/uv/) (uv only to read the public datasets).

```bash
uv run tools/refs.py --go      # fetches the public reference texts (about 1.37 GB); checks each file's full SHA-256
python3 tools/score.py         # scores every file in results/outputs/; writes results/scores.*
python3 infra/cost.py          # speed and cost tables; writes infra/cost.md
```

[data/clips.jsonl](data/clips.jsonl) lists every clip with:
- its public dataset, at a full commit id
- the file, with its size and SHA-256
- the text column
- the row, or the audio file name

The reference texts are not copied here: [tools/refs.py](tools/refs.py) reads them from the datasets themselves. The scorer stops if an output file has a missing, duplicate or unknown clip.

## Test sets

| Set | Source on Hugging Face |
|---|---|
| FLEURS Hindi, Kathbath Hindi, Gramvaani Hindi | Vistaar benchmark copies: `Trelis/vistaar-hi-fleurs-test`, `Trelis/vistaar-hi-kathbath-test`, `Trelis/vistaar-hi-gramvaani-test` |
| FLEURS Bengali and English | `google/fleurs` |
| MUCS 2021 Hindi-English | `dianavdavidson/MUCS-Hinglish` |

Each dataset keeps its own licence. This repository holds no audio and no reference text from them.

## Licence

- **Code** (`tools/`, `infra/cost.py`): MIT, see [LICENSE](LICENSE).
- **Scores, tables and Meetly v12's outputs:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please credit "Dictum Technologies Private Limited, Meetly speech benchmark".
- **Other systems' outputs:** included only so the scores can be checked. No licence is granted for them.

Questions: [meetly.technology](https://meetly.technology)
