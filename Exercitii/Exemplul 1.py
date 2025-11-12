# Clasificator Bayes Naiv - exemplul cu activitatea sportivă
# Datele din tabel (14 instanțe)
data = [
    ["Soare", "Mare", "Mare", "Absent", "Nu"],
    ["Soare", "Mare", "Mare", "Prezent", "Nu"],
    ["Înnorat", "Mare", "Mare", "Absent", "Da"],
    ["Ploaie", "Medie", "Mare", "Absent", "Da"],
    ["Ploaie", "Mică", "Normală", "Absent", "Da"],
    ["Ploaie", "Mică", "Normală", "Prezent", "Nu"],
    ["Înnorat", "Mică", "Normală", "Prezent", "Da"],
    ["Soare", "Medie", "Mare", "Absent", "Nu"],
    ["Soare", "Mică", "Normală", "Absent", "Da"],
    ["Ploaie", "Medie", "Normală", "Absent", "Da"],
    ["Soare", "Medie", "Normală", "Prezent", "Da"],
    ["Înnorat", "Medie", "Mare", "Prezent", "Da"],
    ["Înnorat", "Mare", "Normală", "Absent", "Da"],
    ["Ploaie", "Medie", "Mare", "Prezent", "Nu"]
]

# Instanța nouă (de clasificat)
new_instance = ["Soare", "Mare", "Normală", "Absent"]

# Calculăm P(Y)
total = len(data)
count_da = sum(1 for d in data if d[4] == "Da")
count_nu = total - count_da

p_da = count_da / total
p_nu = count_nu / total

print(f"P(Y=Da)={p_da:.2f}, P(Y=Nu)={p_nu:.2f}")

# Funcție pentru a calcula P(Xi|Y)
def cond_prob(attr_index, attr_value, y_value):
    subset = [d for d in data if d[4] == y_value]
    count_attr = sum(1 for d in subset if d[attr_index] == attr_value)
    return count_attr / len(subset) if len(subset) > 0 else 0

# Calculăm P(X|Y) pentru fiecare atribut
def compute_class_prob(instance, y_value, prior):
    prob = prior
    for i in range(4):  # avem 4 atribute
        p = cond_prob(i, instance[i], y_value)
        prob *= p
        print(f"P({instance[i]}|{y_value}) = {p:.3f}")
    return prob

p_x_given_da = compute_class_prob(new_instance, "Da", p_da)
p_x_given_nu = compute_class_prob(new_instance, "Nu", p_nu)

print("\nProbabilități finale (ne-normalizate):")
print(f"P(Y=Da|X) ∝ {p_x_given_da:.8f}")
print(f"P(Y=Nu|X) ∝ {p_x_given_nu:.8f}")

if p_x_given_da > p_x_given_nu:
    print("\n✅ Decizie: Activitatea sportivă se VA practica (Da)")
else:
    print("\n❌ Decizie: Activitatea sportivă NU se va practica (Nu)")
