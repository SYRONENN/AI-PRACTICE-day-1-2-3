import math

def calc_cosine_similarity(v1, v2):
    dot = sum(a * b for a, b in zip(v1, v2))
    norm1 = math.sqrt(sum(a * a for a in v1))
    norm2 = math.sqrt(sum(b * b for b in v2))
    return dot / (norm1 * norm2)

vec_a = [1.0, 0.2, 0.0, 0.5, 0.1]
vec_b = [0.9, 0.3, 0.0, 0.4, 0.1]
vec_c = [0.0, 0.0, 1.0, 0.1, 0.9]

print("Длина вектора:", len(vec_a))
print("Первый и последний:", vec_a[0], vec_a[-1])

sim_ab = calc_cosine_similarity(vec_a, vec_b)
sim_ac = calc_cosine_similarity(vec_a, vec_c)
sim_aa = calc_cosine_similarity(vec_a, vec_a)
print(f"Сходство A и B: {sim_ab:.4f}, A и C: {sim_ac:.4f}, A с самим собой: {sim_aa:.4f}")
