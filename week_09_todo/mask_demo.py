import torch
from attention_demo import make_example
from attention_math import attention

if __name__ == "__main__":
    _,ids,_,q,k,v =  make_example()
    length = ids.size(-1)
    mask = torch.ones(length,length,dtype=torch.bool).triu(1)
    out,weights = attention(q,k,v,mask=mask)
    print("mask:",mask.int())
    print("weights:",weights[0])
    assert torch.count_nonzero(weights[0][mask]).item() == 0
    assert torch.allclose(weights.sum(dim=-1), torch.ones(1, length))

    changed = v.clone()
    changed[:, -1, :] += 10
    masked,_ = attention(q, k, changed, mask=mask)
    full_before, _ = attention(q, k, v)
    full_after, _ = attention(q, k, changed)
    print("masked first unchanged:", torch.allclose(out[:, 0], masked[:, 0]))
    print("full first unchanged:", torch.allclose(full_before[:, 0], full_after[:, 0]))
    assert torch.allclose(out[:, 0], masked[:, 0])
    assert not torch.allclose(full_before[:, 0], full_after[:, 0])

