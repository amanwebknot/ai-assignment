# Decoding Experiment

## Objective

To compare how different decoding parameters affect LLM outputs.

## Prompt Used

Explain Artificial Intelligence in simple words.

---

## Results

| Temperature | Top_p | Observation |
|---|---|---|
| 0.0 | 0.1 | Highly deterministic and stable |
| 0.3 | 0.5 | Controlled and balanced |
| 0.7 | 0.9 | More natural and flexible |
| 1.0 | 1.0 | Creative but less predictable |

---

## Insights

### Determinism vs Creativity

- Lower temperature values produce repetitive and consistent outputs.
- Higher temperature values increase creativity and randomness.
- top_p controls token selection diversity.

### Production Safe Configurations

Recommended:
- temperature = 0.2–0.5
- top_p = 0.7–0.9

These values provide balanced and reliable responses.

---

## Conclusion

Decoding parameters significantly impact model behavior.
Choosing the correct configuration depends on the use case:
- Low temperature → factual systems
- High temperature → creative systems
