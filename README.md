try to train and make a gpt like structure which reply on giving a new prompt

CharacterGPT

A lightweight GPT-style Transformer trained at the character level. Given a sequence of characters, the model predicts the next character and can generate coherent text by autoregressively sampling one character at a time.  




Input Characters
       ↓
Character Embedding
       ↓
Positional Embedding
       ↓
N Transformer Blocks
    ├─ Multi-Head Self Attention
    ├─ Feed Forward Network
    └─ Residual Connections + LayerNorm
       ↓
Linear Projection
       ↓
Softmax
       ↓
Next Character Prediction
