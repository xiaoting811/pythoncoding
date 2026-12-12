from pathlib import Path
import torch
from dataset import ToyDataset
from model import SmallMLP

BASE =  Path(__file__).resolve().parent
out = BASE / "output"/"lr_001"

def load_model():
    model = SmallMLP()
    state = torch.load(out / "model.pt",map_location="cpu",
                       weights_only=True)
    model.load_state_dict(state)
    model.eval()
    return model

if __name__ == "__main__":
    model = load_model()
    ds = ToyDataset("val")
    with torch.no_grad():
        scores = model(ds.x[:1])
    print(ds.rows[0]["sample_id"],scores.tolist())
    print("prediction:",scores.argmax(dim=1).item())
