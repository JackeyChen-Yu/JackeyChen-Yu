[← Xinyu Chen](../README.md)

# CARE-Route

**When should an agent widen its tool search?**

Consider two requests about the same sold-out beanie.

- “Let me know when it’s back in stock.”
- “Buy it for me as soon as it’s back in stock.”

A restock alert handles the first request. The second requires an automatic purchase. If the catalog only offers alerts, the agent should decline the second request. A tool can match the topic perfectly and still do the wrong thing.

## The experiment

I compared three ways to build a shortlist of five tools from a catalog of 40 tools in six categories. The model could pick one tool or return `NONE`.

1. **Single category** searches only the highest-scoring category.
2. **Fallback** searches all 40 tools when the top two category scores differ by less than 0.10. I chose that threshold on a separate development set of 40 requests.
3. **Global search** ranks all 40 tools for every request and sends the top five to the model.

## Results

| Search strategy | Correct decisions | Recall@5 | Mean input tokens |
| --- | ---: | ---: | ---: |
| Single category | 149 / 168 | 85.48% | 266.6 |
| Fallback | 163 / 168 | 97.58% | 265.7 |
| Global search | 164 / 168 | 98.39% | 264.6 |

Correct decisions include valid refusals. Recall@5 covers the 124 requests with a matching tool. The other 44 required abstention.

The fallback rule widened the search on 96 requests. It fixed 15 mistakes and introduced one. Global search still made one more correct decision with a similar input length, so **I’d start with global search for a catalog this small**.

The benchmark combines 120 original synthetic requests and 24 pairs added later to probe failure cases. The one-decision gap is too small to draw broad conclusions. My next test would vary catalog size and measure retrieval latency alongside accuracy.

[Back to the profile](https://github.com/JackeyChen-Yu)
