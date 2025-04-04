import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset, random_split


# Define an adaptive feedforward neural network
class AdaptiveNN(nn.Module):
    def __init__(self, input_size, hidden_layers, output_size):
        super(AdaptiveNN, self).__init__()
        layers = []
        prev_size = input_size

        for hidden_size in hidden_layers:
            layers.append(nn.Linear(prev_size, hidden_size))
            layers.append(nn.ReLU())
            prev_size = hidden_size

        layers.append(nn.Linear(prev_size, output_size))
        self.network = nn.Sequential(*layers)

    def forward(self, x):
        return self.network(x)


# Generate some dummy data for regression
X = torch.rand(100, 2)  # 100 samples, 10 features each
y = torch.rand(100, 1)  # Regression target

# Split dataset into train and test sets
train_size = int(0.8 * len(X))
test_size = len(X) - train_size
train_dataset, test_dataset = random_split(TensorDataset(X, y), [train_size, test_size])

train_loader = DataLoader(train_dataset, batch_size=10, shuffle=True)
test_loader = DataLoader(test_dataset, batch_size=10, shuffle=False)

# Initialize model, loss function, and optimizer
input_size = 2
hidden_layers = [1]  # Adjustable hidden layers
output_size = 1
model = AdaptiveNN(input_size, hidden_layers, output_size)

criterion = nn.MSELoss()
optimizer = optim.SGD(model.parameters(), lr=0.01)  # Using Stochastic Gradient Descent


# Training loop with weight extraction
epochs = 100
for epoch in range(epochs):
    epoch_loss = 0
    for batch_idx, (X_batch, y_batch) in enumerate(train_loader):
        optimizer.zero_grad()
        outputs = model(X_batch)
        loss = criterion(outputs, y_batch)
        loss.backward()
        optimizer.step()
        epoch_loss += loss.item()

        # Print weights after each batch update
        print(f"Epoch [{epoch + 1}/{epochs}], Batch [{batch_idx + 1}/{len(train_loader)}], Loss: {loss.item():.6f}")
        for i, layer in enumerate(model.network):
            if isinstance(layer, nn.Linear):
                print(f"Layer {i // 2 + 1} Weights:", layer.weight.data)
        print("-----------------------------")

    # Print epoch training loss
    avg_train_loss = epoch_loss / len(train_loader)
    print(f"Epoch [{epoch + 1}/{epochs}] Average Training Loss: {avg_train_loss:.6f}")

    # Evaluate on test set
    model.eval()
    test_loss = 0
    with torch.no_grad():
        for X_test, y_test in test_loader:
            test_outputs = model(X_test)
            test_loss += criterion(test_outputs, y_test).item()
    avg_test_loss = test_loss / len(test_loader)
    print(f"Epoch [{epoch + 1}/{epochs}] Average Test Loss: {avg_test_loss:.6f}")
    model.train()

print("Training Complete!")
