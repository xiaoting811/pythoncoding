import re

SAMPLES = ["x = x + 1","if x == 2:"]

def tokenize(text):
    pattern = r"[A-Za-z_][A-Za-z_0-9]*|[0-9]+|==|[^\s]"
    return re.findall(pattern, text)

if __name__ == "__main__":
    for text in SAMPLES:
        print(text,"->",tokenize(text))
    assert tokenize("x=x+1") == tokenize("x = x + 1")
    assert tokenize("if x == 2:") == ["if", "x", "==", "2", ":"]
