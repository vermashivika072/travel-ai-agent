import torch
from mini_llm import MiniLLM
from tokenizer import encode, decode, vocab_size

model = MiniLLM(vocab_size)
model.eval()

start = torch.tensor([[encode("h")[0]]])

for _ in range(50):
    out = model(start)
    next_char = torch.argmax(out[:, -1, :], dim=-1)
    start = torch.cat([start, next_char.unsqueeze(0)], dim=1)

print(decode(start[0].tolist()))
