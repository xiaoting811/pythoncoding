import csv
import torch
from dataset import ToyDataset
from load_one import out ,load_model

def read_reference(path):
    with open (path,encoding="utf-8",newline="") as file:
        rows = list(csv.DictReader(file))
    ref = {r["sample_id"]:int(r["y_pred"]) for r in rows}
    # 检测csv里面有没有相同的sample_id
    if len(rows) != len(ref):
        raise ValueError("Duplicate reference ID")
    return ref

def compare(ref,actual):
    if set(ref) != set(actual):
        raise ValueError("different sample IDs")
    return sorted(k for k in ref if ref[k] != actual[k])

if __name__ == "__main__":
    ds = ToyDataset("val")
    model = load_model()
    with torch.no_grad():
        preds = model(ds.x).argmax(dim=1).tolist()
    ids = [r["sample_id"] for r in ds.rows]
    if len(set(ids)) != len(ids) or len(ids) != len(preds):
        raise ValueError("Mismatch in number of IDs and predictions")
    actual  = dict(zip(ids,preds))
    ref = read_reference(out/"val_predictions.csv")
    if len(ref) != 40:
        raise ValueError("expected 40 samples")
    diff = compare(ref,actual)
    wrong = [r["sample_id"] for r in ds.rows if actual[r["sample_id"]] != int(r["label"])]
    print("matched:",len(ref)-len(diff),"/",len(ref),diff)
    print("correct:",len(ref) - len(wrong),"/",len(ref),wrong)
    if diff:
        raise AssertionError("reload predictions changed")
