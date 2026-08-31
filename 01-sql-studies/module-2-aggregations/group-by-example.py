import sqlite3

def run_db_example():
    # 1. Conectar ao banco de dados (será criado na memória RAM para testes rápidos)
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    print("🔌 Conectado ao banco de dados SQLite temporário (em memória).\n")

    # 2. Criar a tabela 'CopasDoMundo'
    cursor.execute("""
        CREATE TABLE CopasDoMundo (
            ano INTEGER PRIMARY KEY,
            campeao TEXT,
            gols_marcados INTEGER,
            pais_sede TEXT
        );
    """)
    print("📋 Tabela 'CopasDoMundo' criada com sucesso.")

    # 3. Inserir os 7 registros de exemplo
    dados_copas = [
        (1958, 'Brasil', 16, 'Suécia'),
        (1962, 'Brasil', 14, 'Chile'),
        (1970, 'Brasil', 19, 'México'),
        (1994, 'Brasil', 11, 'EUA'),
        (1998, 'França', 15, 'França'),
        (2002, 'Brasil', 18, 'Japão/Coreia'),
        (2006, 'Itália', 12, 'Alemanha')
    ]

    cursor.executemany("""
        INSERT INTO CopasDoMundo (ano, campeao, gols_marcados, pais_sede)
        VALUES (?, ?, ?, ?);
    """, dados_copas)
    conexao.commit()
    print(f"📥 {len(dados_copas)} registros de Copas inseridos com sucesso.\n")

    # 4. Executar a Query utilizando GROUP BY, COUNT e AVG
    query = """
        SELECT 
            campeao, 
            COUNT(ano) AS total_titulos, 
            AVG(gols_marcados) AS media_gols
        FROM CopasDoMundo
        GROUP BY campeao;
    """

    cursor.execute(query)
    resultados = cursor.fetchall()

    # 5. Exibir os resultados formatados (Controle de Qualidade!)
    print("📊 RESULTADO DA QUERY COM GROUP BY:")
    print("-" * 50)
    print(f"{'Campeão':<12} | {'Títulos':<8} | {'Média de Gols':<13}")
    print("-" * 50)
    for linha in resultados:
        campeao, titulos, media = linha
        print(f"{campeao:<12} | {titulos:<8} | {media:<13.1f}")
    print("-" * 50)

    # Fechar a conexão
    conexao.close()

if __name__ == "__main__":
    run_db_example()
