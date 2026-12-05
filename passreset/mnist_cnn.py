import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))
])

train_dataset = datasets.MNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)

test_dataset = datasets.MNIST(
    root="./data",
    train=False,
    download=True,
    transform=transform
)

train_loader = DataLoader(train_dataset, batch_size=64, shuffle=True)
test_loader = DataLoader(test_dataset, batch_size=64)

class CNN(nn.Module):

    def __init__(self):
        super().__init__()

        self.conv = nn.Sequential(
            nn.Conv2d(1,20,5),
            nn.ReLU(),
            nn.MaxPool2d(2),

            nn.Conv2d(20,50,5),
            nn.ReLU(),
            nn.MaxPool2d(2)
        )

        self.fc = nn.Sequential(
            nn.Flatten(),
            nn.Linear(800,500),
            nn.ReLU(),
            nn.Linear(500,10)
        )

    def forward(self,x):
        x=self.conv(x)
        x=self.fc(x)
        return x

model=CNN()

criterion=nn.CrossEntropyLoss()

optimizer=optim.Adam(model.parameters(),lr=0.001)

epochs=10

for epoch in range(epochs):

    model.train()

    running_loss=0

    for images,labels in train_loader:

        optimizer.zero_grad()

        outputs=model(images)

        loss=criterion(outputs,labels)

        loss.backward()

        optimizer.step()

        running_loss+=loss.item()

    print(f"Epoch {epoch+1} Loss {running_loss:.4f}")

correct=0
total=0

model.eval()

with torch.no_grad():

    for images,labels in test_loader:

        outputs=model(images)

        _,pred=torch.max(outputs,1)

        total+=labels.size(0)

        correct+=(pred==labels).sum().item()

print("Testing Accuracy:",100*correct/total,"%")