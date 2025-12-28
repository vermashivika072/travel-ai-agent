import torch
from mini_llm import MiniLLM
from tokenizer import encode, vocab_size

model = MiniLLM(vocab_size)
loss_fn = torch.nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

text = open("llm_from_scratch/data.txt").read()
data = torch.tensor(encode(text)).unsqueeze(0)

for epoch in range(200):
    optimizer.zero_grad()
    output = model(data[:, :-1])
    loss = loss_fn(
        output.reshape(-1, vocab_size),
        data[:, 1:].reshape(-1)
    )
    loss.backward()
    optimizer.step()

    if epoch % 50 == 0:
        print("Epoch:", epoch, "Loss:", loss.item())
