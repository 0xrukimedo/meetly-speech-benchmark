# Scores

Written by `python3 tools/score.py`. Lower is better. 95% ranges: 10000 bootstrap draws (seed 7) of whole groups of clips, where clips that share a reference sentence form one group. Ranges are not adjusted for the number of comparisons.

### Hindi, read speech (FLEURS): 418 clips (265 distinct sentences), 81 min

| System | Word errors | 95% range | Letter errors |
|---|---|---|---|
| Meetly v12 | 11.5% | 10.4-12.7 | 4.7% |
| Meetly v12, English in English letters | 17.8% | 16.5-19.2 | 15.7% |
| Open model F | 10.9% | 9.8-12.1 | 4.4% |
| Open model C | 10.4% | 9.3-11.6 | 4.3% |

Paired 95% ranges on the same draws, other system minus Meetly v12, in points. Below zero: the other system made fewer errors. A range that includes zero means no clear difference was found, not that the two are equal.

- Meetly v12, English in English letters: word errors +5.3 to +7.4 (Meetly v12 fewer errors)
- Open model F: word errors -1.0 to -0.2 (Open model F fewer errors)
- Open model C: word errors -1.6 to -0.6 (Open model C fewer errors)

### Hindi, read speech (Kathbath): 300 clips (300 distinct sentences), 28 min

| System | Word errors | 95% range | Letter errors |
|---|---|---|---|
| Meetly v12 | 12.4% | 10.9-14.0 | 3.6% |
| Meetly v12, English in English letters | 21.2% | 19.3-23.1 | 18.2% |
| Open model F | 11.7% | 10.2-13.3 | 3.4% |
| Open model C | 11.1% | 9.6-12.6 | 3.2% |

Paired 95% ranges on the same draws, other system minus Meetly v12, in points. Below zero: the other system made fewer errors. A range that includes zero means no clear difference was found, not that the two are equal.

- Meetly v12, English in English letters: word errors +7.2 to +10.3 (Meetly v12 fewer errors)
- Open model F: word errors -1.3 to -0.1 (Open model F fewer errors)
- Open model C: word errors -1.9 to -0.8 (Open model C fewer errors)

### Hindi, phone-in radio (Gramvaani): 300 clips (299 distinct sentences), 49 min

| System | Word errors | 95% range | Letter errors |
|---|---|---|---|
| Meetly v12 | 21.8% | 20.4-23.1 | 9.8% |
| Meetly v12, English in English letters | 31.1% | 29.3-33.0 | 22.2% |
| Open model F | 19.5% | 18.2-20.8 | 9.0% |
| Open model C | 19.4% | 18.2-20.7 | 8.7% |

Paired 95% ranges on the same draws, other system minus Meetly v12, in points. Below zero: the other system made fewer errors. A range that includes zero means no clear difference was found, not that the two are equal.

- Meetly v12, English in English letters: word errors +8.1 to +10.7 (Meetly v12 fewer errors)
- Open model F: word errors -2.9 to -1.6 (Open model F fewer errors)
- Open model C: word errors -3.1 to -1.5 (Open model C fewer errors)

### Bengali, read speech (FLEURS): 300 clips (219 distinct sentences), 67 min

| System | Word errors | 95% range | Letter errors |
|---|---|---|---|
| Meetly v12 | 16.2% | 14.6-17.9 | 5.2% |
| Meetly v12, English in English letters | 27.4% | 25.0-29.7 | 17.3% |
| Open model F | 15.0% | 13.4-16.8 | 4.9% |
| Open model C | 13.7% | 12.1-15.4 | 4.6% |

Paired 95% ranges on the same draws, other system minus Meetly v12, in points. Below zero: the other system made fewer errors. A range that includes zero means no clear difference was found, not that the two are equal.

- Meetly v12, English in English letters: word errors +9.2 to +13.2 (Meetly v12 fewer errors)
- Open model F: word errors -1.8 to -0.4 (Open model F fewer errors)
- Open model C: word errors -3.2 to -1.8 (Open model C fewer errors)

### English, read speech (FLEURS, 40 clips): 40 clips (40 distinct sentences), 6 min

| System | Word errors | 95% range | Letter errors |
|---|---|---|---|
| Meetly v12 | 16.8% | 13.2-20.7 | 10.0% |
| Meetly v12, English in English letters | 9.8% | 7.0-12.8 | 4.7% |
| Open model F | 8.1% | 5.5-10.8 | 4.7% |
| Open model F, English in English letters | 7.4% | 4.9-9.8 | 4.3% |
| Open model C | 9.1% | 6.1-12.5 | 6.1% |

Paired 95% ranges on the same draws, other system minus Meetly v12, English in English letters, in points. Below zero: the other system made fewer errors. A range that includes zero means no clear difference was found, not that the two are equal.

- Meetly v12: word errors +3.8 to +10.7 (Meetly v12, English in English letters fewer errors)
- Open model F: word errors -4.3 to +1.0 (no clear difference)
- Open model F, English in English letters: word errors -4.9 to +0.0 (no clear difference)
- Open model C: word errors -3.4 to +2.5 (no clear difference)

### Hindi-English mixed (MUCS 2021): 300 clips (293 distinct sentences), 34 min

| System | Word errors | 95% range | Letter errors | Either alphabet | Either alphabet, clip edges ignored | English reference words written in English letters |
|---|---|---|---|---|---|---|
| Meetly v12 | 63.5% | 58.5-68.8 | 58.4% | 48.0% | 28.5% (25.6-31.6) | 0 of 946 |
| Meetly v12, English in English letters | 47.1% | 42.2-52.1 | 39.0% | 40.3% | 23.5% (20.4-26.6) | 682 of 946 |
| Open model F | 65.4% | 60.1-71.2 | 60.3% | 49.9% | 28.5% (25.5-31.5) | 0 of 946 |
| Open model F, English in English letters | 46.2% | 41.4-51.2 | 38.5% | 39.6% | 23.1% (19.9-26.2) | 693 of 946 |
| Open model C | 64.6% | 59.5-70.1 | 59.8% | 49.2% | 28.3% (25.4-31.4) | 0 of 946 |
| Commercial cloud AI model A | 54.0% | 49.9-58.3 | 48.3% | 41.6% | 26.7% (23.8-29.8) | 206 of 946 |
| Commercial cloud AI model B | 55.2% | 51.1-59.4 | 50.5% | 42.1% | 27.6% (24.6-30.8) | 133 of 946 |

Paired 95% ranges on the same draws, other system minus Meetly v12, English in English letters, in points. Below zero: the other system made fewer errors. A range that includes zero means no clear difference was found, not that the two are equal.

- Meetly v12: word errors +13.3 to +19.7 (Meetly v12, English in English letters fewer errors); either alphabet +6.1 to +9.5 (Meetly v12, English in English letters fewer errors); either alphabet, clip edges ignored +3.8 to +6.4 (Meetly v12, English in English letters fewer errors)
- Open model F: word errors +14.7 to +22.2 (Meetly v12, English in English letters fewer errors); either alphabet +7.4 to +12.3 (Meetly v12, English in English letters fewer errors); either alphabet, clip edges ignored +3.7 to +6.4 (Meetly v12, English in English letters fewer errors)
- Open model F, English in English letters: word errors -1.6 to -0.1 (Open model F, English in English letters fewer errors); either alphabet -1.5 to -0.03 (Open model F, English in English letters fewer errors); either alphabet, clip edges ignored -0.9 to +0.1 (no clear difference)
- Open model C: word errors +14.2 to +21.0 (Meetly v12, English in English letters fewer errors); either alphabet +7.0 to +10.8 (Meetly v12, English in English letters fewer errors); either alphabet, clip edges ignored +3.5 to +6.3 (Meetly v12, English in English letters fewer errors)
- Commercial cloud AI model A: word errors +3.9 to +9.8 (Meetly v12, English in English letters fewer errors); either alphabet -0.8 to +2.9 (no clear difference); either alphabet, clip edges ignored +2.1 to +4.4 (Meetly v12, English in English letters fewer errors)
- Commercial cloud AI model B: word errors +4.9 to +11.2 (Meetly v12, English in English letters fewer errors); either alphabet -0.3 to +3.7 (no clear difference); either alphabet, clip edges ignored +2.9 to +5.5 (Meetly v12, English in English letters fewer errors)
