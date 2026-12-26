# Lexical Density (Document Feature)

Measures the density of information in a text as the proportion of content words to total words.

## Formula

$$\text{Lexical Density} = \frac{\text{Content Words (nouns, verbs, adjectives, adverbs)}}{\text{Total Words}}$$

- **High lexical density**: information-dense (e.g., academic/technical text).
- **Low lexical density**: conversational/spoken text with many function words.

## Usage

```python
from lexical_density import lexical_density

text = "Lexical density measures information density in text."
print(lexical_density(text))