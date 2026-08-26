from pathlib import Path

# Pega a pasta onde o PyCharm está rodando atualmente
caminho_atual = Path.cwd()

# Se você já estiver dentro de 'data-journey', usamos a pasta atual.
# Se não estiver, nós criamos a pasta 'data-journey'.
if caminho_atual.name == "data-journey":
    caminho_base = caminho_atual
else:
    caminho_base = caminho_atual / "data-journey"

# Lista de subpastas
pastas_para_criar = [
    "00-planning",
    "01-sql-studies/module-1-basics",
    "01-sql-studies/module-2-aggregations",
    "01-sql-studies/module-3-joins",
    "01-sql-studies/module-4-sqlite",
    "02-python-studies/basic-exercises",
    "02-python-studies/test-scripts",
    "03-projects/01-currency-pipeline-sqlite/src",
    "03-projects/01-currency-pipeline-sqlite/data",
    "99-temp-files"
]

print(f"🚀 Creating folder structure at:\n👉 {caminho_base}\n")

for subpasta in pastas_para_criar:
    caminho_completo = caminho_base / subpasta
    caminho_completo.mkdir(parents=True, exist_ok=True)
    print(f"  ✔ Created: {subpasta}")

print("\n🎉 Folder structure successfully created and aligned!")