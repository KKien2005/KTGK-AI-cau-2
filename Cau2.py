from kanren import Relation, facts, run, var, conde

# ===== Khai báo quan hệ =====
parent = Relation()
bloodbrother = Relation()

# ===== Dữ kiện =====
facts(parent,
    ("John", "Jack"),
    ("John", "Cathy")
)

facts(bloodbrother,
    ("Cathy", "Jonas"),
)

# ===== Biến logic =====
x, y, z = var(), var(), var()

# ===== Luật =====

def parent_rule(x, y, z):
    """Nếu Parent(x,y) và BloodBrother(y,z) thì Parent(x,z)."""
    return conde([parent(x, y), bloodbrother(y, z)])

def bloodbrother_rule1(x, y, z):
    """Nếu Parent(x,y) và Parent(x,z) thì BloodBrother(y,z)."""
    return conde([parent(x, y), parent(x, z)])

def bloodbrother_rule2(x, y):
    """Nếu BloodBrother(x,y) thì BloodBrother(y,x)."""
    return conde([bloodbrother(x, y)])

# ===== SUY DIỄN =====

# 1. Ai là bố của Jonas? 
father_of_jonas = run(0, x, parent_rule(x, y, "Jonas"))

print("Ai là bố của Jonas?:", list(father_of_jonas))
