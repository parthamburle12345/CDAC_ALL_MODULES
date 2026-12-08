'''
Hello, this is a basic PyTorch script.
Each model has 1 input, and learns to extract formula for converting celsius to fahrenheit.
z = w.x + b
# where w is the weight, x is the input, and b is the bias.
F = 3 * C + 100
'''

import torch
import torch.nn as nn

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Using device:", device)
print(torch.__version__)

# Input and target tensors
celsius = torch.tensor(
    [[-20.0], [-10.0], [0.0], [10.0], [20.0], [25.0], [30.0], [37.0], [100.0]],
    dtype=torch.float32,
    device=device,
)

fahrenheit = torch.tensor(
    [[40.0], [70.0], [100.0], [130.0], [160.0], [175.0], [190.0], [211.0], [400.0]],
    dtype=torch.float32,
    device=device,
)

# TODO 1: Create a single linear layer (1 input feature -> 1 output value) and move it to `device`
model = nn.Linear(in_features=1, out_features=1)
model.to(device)

# TODO 2: Define MSELoss and SGD optimizer (lr=0.0001)
loss_fn = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.0001)

# TODO 3: Train the model for 50000 epochs (zero_grad -> forward -> loss -> backward -> step)
# Print loss every 1000 epochs
for epoch in range(1, 50000):
    optimizer.zero_grad()

    predictions = model(celsius)

    loss = loss_fn(predictions, fahrenheit)
    loss.backward()
    optimizer.step()

    if epoch % 1000 == 0:
        print(f"Epoch {epoch}, Loss: {loss.item():.4f}")")
# TODO 4: Inspect learned weight and bias, and print the learned equation F = w * C + b
learned_w = model.weight.item()
learned_b = model.bias.item()
print(f"Learned equation: F = {learned_w:.4f} * C + {learned_b:.4f}")

# TODO 5: Put model in eval mode, use torch.no_grad(), and predict Fahrenheit for 40°C (should be 220.0°F)
model.eval()

with torch.no_grad():
    test_celsius = torch.tensor([[40.0]], dtype=torch.float32, device=device)
    test_fahrenheit = model(test_celsius)
    print(f"Predicted Fahrenheit for 40°C: {test_fahrenheit.item():.2f}")