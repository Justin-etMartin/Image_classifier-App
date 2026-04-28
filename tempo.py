import torch
from torchvision import models

model = models.googlenet(pretrained=True)
torch.save(model.state_dict(), "googlenet.pth")