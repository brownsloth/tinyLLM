import numpy as np 

def matmul(a, b):
    return np.matmul(a, b)

def dot_product(q, k):
    return matmul(q, k.transpose(0, 1, 3, 2))  # for batched multi-head

def softmax(x, axis=-1):
	x = x - np.max(x, axis=axis, keepdims=True)
	exps = np.exp(x)
	return exps/np.sum(exps, axis=axis, keepdims=True)

def normalize(x, eps=1e-5):
    mean = x.mean(axis=-1, keepdims=True)
    var = x.var(axis=-1, keepdims=True)
    return (x - mean) / np.sqrt(var + eps)

def relu(x):
    return np.maximum(0, x)

def scale_shift(x, w, b):
    return np.dot(x, w) + b

def residual_add(x, y):
    return x + y

def token_lookup(embedding_matrix, token_ids):
    return embedding_matrix[token_ids]

def sample_from_logits(logits, temperature=1.0):
    probs = softmax(logits / temperature, axis=-1)
    return np.array([np.random.choice(len(p), p=p) for p in probs])