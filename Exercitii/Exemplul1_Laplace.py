from collections import Counter

# ===============================
# DATELE DIN EXEMPLU
# ===============================
data = [
    ("Soare", "Mare", "Mare", "Absent", "Nu"),
    ("Soare", "Mare", "Mare", "Prezent", "Nu"),
    ("Inorat", "Mare", "Mare", "Absent", "Da"),
    ("Ploaie", "Medie", "Mare", "Absent", "Da"),
    ("Ploaie", "Scazuta", "Normala", "Absent", "Da"),
    ("Ploaie", "Scazuta", "Normala", "Prezent", "Nu"),
    ("Inorat", "Scazuta", "Normala", "Prezent", "Da"),
    ("Soare", "Medie", "Mare", "Absent", "Nu"),
    ("Soare", "Scazuta", "Normala", "Absent", "Da"),
    ("Ploaie", "Medie", "Normala", "Absent", "Da"),
    ("Soare", "Medie", "Normala", "Prezent", "Da"),
    ("Inorat", "Medie", "Mare", "Prezent", "Da"),
    ("Inorat", "Mare", "Normala", "Absent", "Da"),
    ("Ploaie", "Medie", "Mare", "Prezent", "Nu")
]

# ===============================
# INSTANȚA NOUĂ
# ===============================
instanta = ("Inorat", "Mare", "Normala", "Absent")

atribute = ["Stare_vremii", "Temperatura", "Umiditate", "Vant"]
clase = ["Da", "Nu"]

# ===============================
# ÎMPĂRȚIRE PE CLASE
# ===============================
da = [x for x in data if x[4] == "Da"]
nu = [x for x in data if x[4] == "Nu"]

n_total = len(data)
n_da = len(da)
n_nu = len(nu)

# ===============================
# PROBABILITĂȚI A PRIORI
# ===============================
p_da = n_da / n_total
p_nu = n_nu / n_total

print("Probabilități a priori:")
print(f"P(Y=Da) = {n_da}/{n_total} = {p_da:.3f}")
print(f"P(Y=Nu) = {n_nu}/{n_total} = {p_nu:.3f}")
print("--------------------------------------------------")


# ===============================
# FUNCȚIA DE PROBABILITATE CU LAPLACE
# ===============================
def prob_laplace(val, idx, subset, valori_posibile):
    n_ij = sum(1 for x in subset if x[idx] == val)
    n_j = len(subset)
    K = len(valori_posibile)
    p = (n_ij + 1) / (n_j + K)
    return p, n_ij, n_j, K


# ===============================
# VALORI POSIBILE PT FIECARE ATRIBUT
# ===============================
valori_posibile = {
    0: set(x[0] for x in data),
    1: set(x[1] for x in data),
    2: set(x[2] for x in data),
    3: set(x[3] for x in data)
}

# ===============================
# CALCULEAZĂ PROBABILITĂȚILE CONDIȚIONATE
# ===============================
p_x_da = 1
p_x_nu = 1

print("Probabilități condiționate cu netezire Laplace:\n")

for i, nume in enumerate(atribute):
    p_da_i, n_ij_da, n_j_da, K = prob_laplace(instanta[i], i, da, valori_posibile[i])
    p_nu_i, n_ij_nu, n_j_nu, _ = prob_laplace(instanta[i], i, nu, valori_posibile[i])

    print(f"Atribut: {nume}")
    print(f"  P({instanta[i]} | Da) = ({n_ij_da}+1)/({n_j_da}+{K}) = {p_da_i:.3f}")
    print(f"  P({instanta[i]} | Nu) = ({n_ij_nu}+1)/({n_j_nu}+{K}) = {p_nu_i:.3f}")

    p_x_da *= p_da_i
    p_x_nu *= p_nu_i
    print("--------------------------------------------------")

# ===============================
# CALCUL FINAL BAYES
# ===============================
p_final_da = p_da * p_x_da
p_final_nu = p_nu * p_x_nu

print("\nProdusul probabilităților condiționate:")
print(f"P(X|Da) = {p_x_da:.6f}")
print(f"P(X|Nu) = {p_x_nu:.6f}")

print("\nProbabilitățile finale (ne-normalizate):")
print(f"P(Y=Da|X) ∝ P(Y=Da)*P(X|Da) = {p_da:.3f} * {p_x_da:.6f} = {p_final_da:.8f}")
print(f"P(Y=Nu|X) ∝ P(Y=Nu)*P(X|Nu) = {p_nu:.3f} * {p_x_nu:.6f} = {p_final_nu:.8f}")

print("\n==============================")
if p_final_da > p_final_nu:
    print("DECIZIE FINALĂ: SE JOACĂ (Da)")
else:
    print("DECIZIE FINALĂ: NU SE JOACĂ (Nu)")
print("==============================")
