from pathlib import Path

gitignore_content = """# Ignore PyCharm configuration files
.idea/

# Ignore local SQLite databases
*.db
*.sqlite
*.sqlite3

# Ignore Python caches and virtual environments
__pycache__/
*.pyc
venv/
.venv/

# Ignore temporary study files
99-temp-files/
.DS_Store
"""

caminho_atual = Path.cwd()
caminho_base = caminho_atual if caminho_atual.name == "data-journey" else caminho_atual / "data-journey"

# Criar o arquivo .gitignore
with open(caminho_base / ".gitignore", "w", encoding="utf-8") as f:
    f.write(gitignore_content)

print("✔ .gitignore successfully created!")