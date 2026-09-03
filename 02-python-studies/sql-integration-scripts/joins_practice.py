import sqlite3

def run_joins_practice():
    # 1. Conecta a um banco de dados temporário na memória RAM (perfeito para testes)
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    print("🔌 Conectado ao SQLite (em memória).\n")

    # 2. Criação da Tabela de Poços (wells)
    cursor.execute("""
                   CREATE TABLE wells (
                                          id INTEGER PRIMARY KEY,
                                          name TEXT
                   );
                   """)
    print("🏢 Tabela 'wells' (Poços) criada.")

    # 3. Criação da Tabela de Perfis (logs)
    cursor.execute("""
                   CREATE TABLE logs (
                                         id INTEGER PRIMARY KEY,
                                         well_id INTEGER,
                                         log_type TEXT,
                                         FOREIGN KEY (well_id) REFERENCES wells (id)
                   );
                   """)
    print("📈 Tabela 'logs' (Perfis) criada.\n")

    # 4. Inserção de dados na tabela 'wells' (Poços A e B)
    dados_wells = [
        (1, 'Well-A'),
        (2, 'Well-B')
    ]
    cursor.executemany("INSERT INTO wells (id, name) VALUES (?, ?);", dados_wells)

    # 5. Inserção de dados na tabela 'logs' (Perfis de Gamma Ray, Resistividade e Densidade)
    dados_logs = [
        (101, 1, 'Gamma Ray'),
        (102, 1, 'Resistivity'),
        (103, 2, 'Density')
    ]
    cursor.executemany("INSERT INTO logs (id, well_id, log_type) VALUES (?, ?, ?);", dados_logs)

    conexao.commit()
    print("📥 Dados inseridos com sucesso em ambas as tabelas.\n")

    # 6. Execução do INNER JOIN que você estruturou!
    query = """
            SELECT wells.name, logs.log_type
            FROM wells
                     INNER JOIN logs ON logs.well_id = wells.id; \
            """

    cursor.execute(query)
    resultados = cursor.fetchall()

    # 7. Exibição dos resultados cruzados (Controle de Qualidade)
    print("📊 RESULTADO DO INNER JOIN:")
    print("-" * 45)
    print(f"{'Nome do Poço (wells)':<22} | {'Tipo de Perfil (logs)':<15}")
    print("-" * 45)
    for linha in resultados:
        nome_poco, tipo_perfil = linha
        print(f"{nome_poco:<22} | {tipo_perfil:<15}")
    print("-" * 45)

    conexao.close()

if __name__ == "__main__":
    run_joins_practice()
