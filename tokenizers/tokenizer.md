## Tokenizer history:

### Papers:
1. [TOKENIZATION AS THE INITIAL PHASE IN NLP](https://aclanthology.org/C92-4173.pdf) -- 1992
2. [Between words and characters:
A Brief History of Open-Vocabulary Modeling and Tokenization in NLP](https://arxiv.org/pdf/2112.10508) -- 2021


## Tokenizer options:

| Type                    | Example                                 | Pros                  | Cons                                  |
|-------------------------|-----------------------------------------|-----------------------|---------------------------------------|
| Character-level         | 'H', 'e', 'l', 'l', 'o'                 | Tiny vocab, never OOV | Long sequences, slow to learn         |
| Word-level              | 'Hello', 'world'                        | Easy to understand    | Massive vocab, can't handle new words |
| Subword/BPE             | 'Hel', 'lo', 'wor', 'ld'                | Good balance          | Needs training, more complex          |
| Unigram (SentencePiece) | Learned probabilistic subwords          | Handles any language  | Harder to interpret                   |
| Byte-level (like GPT-2) | Literally every byte (ASCII to Unicode) | Fully robust          | Token meaning ≠ human word            |
