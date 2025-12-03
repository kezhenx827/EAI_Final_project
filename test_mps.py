import torch

print("MPS Available:", torch.backends.mps.is_available())
print("MPS Built:", torch.backends.mps.is_built())

x = torch.rand(1000, 1000).to("mps")
y = torch.rand(1000, 1000).to("mps")
z = x @ y
print("Done:", z.device)
