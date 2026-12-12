import torch
from torch import nn
from tokenize_code import SAMPLES
from token_ids import build_vacab ,encode


if __name__ == "__main__":
    vocab = build_vacab(SAMPLES)
    ids = torch.tensor(encode(SAMPLES[0],vocab),
                       dtype=torch.long).unsqueeze(0)
    torch.manual_seed(44)
    embedding = nn.Embedding(len(vocab),4)
    x = embedding(ids)
    print("table",tuple(embedding.weight.shape))
    print("IDs:",tuple(ids.shape),"vectors:",tuple(x.shape))
    print("first x: ",x[0,0].tolist())
    print("again x: ",x[0,2].tolist())
    assert x.shape == (1,5,4)
    assert torch.equal(x[0,0],x[0,2])
