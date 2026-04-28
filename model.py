import torch
from torchvision import models
from utils import resource_path

def load_model():
    model = models.googlenet(aux_logits=False)
    model.load_state_dict(
        torch.load(resource_path("assets/googlenet.pth"), map_location="cpu")
    )
    model.eval()
    return model