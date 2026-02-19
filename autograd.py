import torch
import torch.nn as nn
from torch.utils.tensorboard import SummaryWriter

# Define a simple model
class SimpleModel(nn.Module):
    def __init__(self):
        super(SimpleModel, self).__init__()
        self.linear = nn.Linear(10, 10)
        self.conv = nn.Conv1d(1, 1, 1)

    def forward(self, x):
        x = self.linear(x)
        x = self.conv(x)
        return x

model = SimpleModel()

# Prepare a sample input
sample_input = torch.randn(1, 10)

# Create a SummaryWriter and add the model
writer = SummaryWriter('runs/model_visualization')
writer.add_graph(model, sample_input)

writer.close()
