from dataset import ToyDataset

train = ToyDataset("train")
val = ToyDataset("val")
print("train/val:",len(train),len(val))
x,y = val[0]
print("first ID:",val.rows[0]["sample_id"])
print("features:",x.tolist(),"label:",y.item())
