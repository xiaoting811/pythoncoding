import torch
import math

def attention(q,k,v,mask=None):
    scores = (q @ k.transpose(-2,-1)) / math.sqrt(k.size(-1))
    if mask is not None:
        scores = scores.masked_fill(mask,float('-inf'))
    weights = torch.softmax(scores,dim=-1)
    return (weights @ v), weights

if __name__ == '__main__':
    q = torch.tensor([[1.,0.],[0.,1.]])
    k = torch.tensor([[1.,0.],[0.,1.]])
    v = torch.tensor([[10.,0.],[0.,20.]])
    out ,weights = attention(q,k,v)
    print("weights:",weights)
    print("row sums:",weights.sum(dim = -1))
    print("output:",out)
    assert torch.allclose(weights.sum(dim=-1),torch.ones(2))