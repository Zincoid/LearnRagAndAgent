import numpy as np

def get_dot(vec_a, vec_b):
    return np.dot(vec_a, vec_b)

def get_norm(vec):
    return np.sqrt(np.sum(np.square(vec)))

def cosine_similarity(vec_a, vec_b):
    return get_dot(vec_a, vec_b) / (get_norm(vec_b) * get_norm(vec_a))

if __name__ == "__main__":
    a = [0.5, 0.5]
    b = [0.7, 0.75]
    c = [0.5, 0.1]
    print('ab:', cosine_similarity(a, b))
    print('ac:', cosine_similarity(a, c))
