import torch
from torch import nn
from attention_math import  attention
from tokenize_code import SAMPLES,tokenize
from token_ids import  build_vacab,encode


def make_example():
    text = SAMPLES[0]
    vocab = build_vacab(SAMPLES)
    ids = torch.tensor([encode(text,vocab)],dtype = torch.long)
    torch.manual_seed(44)
    x = nn.Embedding(len(vocab),4)(ids)
    q = nn.Linear(4,2,bias=False)(x)
    k = nn.Linear(4,2,bias=False)(x)
    v = nn.Linear(4,3,bias=False)(x)
    return tokenize(text),ids,x,q,k,v

if __name__ == "__main__":
    tokens,ids,x,q,k,v = make_example()
    out,weights = attention(q,k,v)
    print("tokens:",tokens)
    print("IDs/X:",tuple(ids.shape),tuple(x.shape))
    print("Q/K/V:",tuple(q.shape),tuple(k.shape),tuple(v.shape))
    print("weights:",tuple(weights.shape),weights.tolist())
    print("out:",tuple(out.shape),out.tolist())
    assert weights.shape == (1,5,5)
    assert out.shape == (1,5,3)
    assert torch.allclose(weights.sum(dim=-1),torch.ones(1,5))
