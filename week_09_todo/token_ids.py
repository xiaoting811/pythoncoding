from tokenize_code import SAMPLES ,tokenize

def build_vacab(samples):
    vocab = {"<UNK>":0}
    for text in samples:
        for token in tokenize(text):
            if token not  in vocab:
                vocab[token] = len(vocab)
    return vocab

def encode(text,vocab):
    "查到就取对应id 查不到就取0"
    return [vocab.get(token,vocab["<UNK>"])
            for token in tokenize(text)]


if __name__ == "__main__":
    vocab = build_vacab(SAMPLES)
    ids = encode(SAMPLES[0],vocab)
    id_to_token = {idx:token for token,idx in vocab.items()}
    print("vocab:",vocab)  # token 以及其位置标号
    print("IDs:",ids)  # x = x + 1 在vocab中的位置
    print("tokens back:",[id_to_token[idx] for idx in ids])  # 将位置标号转换回token
    print("new input:",encode("y = x + 1",vocab))
    assert ids == [1,2,1,3,4]
    assert encode("y = x + 1",vocab)[0] == 0
