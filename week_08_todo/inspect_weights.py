from model import SmallMLP


total = 0
model = SmallMLP()
for name , value in model.state_dict().items():
    print(name,tuple(value.shape),value.numel())
    total += value.numel()

print(total)


