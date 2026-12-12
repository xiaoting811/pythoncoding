
from load_one import out
from load_and_check import  read_reference, compare

ref = read_reference(out/"val_predictions.csv")
changed = ref.copy()
key = "s171"
changed[key] = 1 - changed[key]
diff = compare(ref, changed)
print("changed IDS:",diff)
assert diff == [key]
assert compare(ref,ref.copy()) == []
