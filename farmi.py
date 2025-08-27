import sqlite3

# Criamos a conexão com o banco e guardamos na variável 'banco'
banco = sqlite3.connect('farmacia.db')

# Criamos a variável cursor
cursor = banco.cursor()

# Criando a tabela 'produtos' com 5 colunas
cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    nome TEXT,
    fabricante TEXT,
    preco REAL,
    quantidade INTEGER,
    validade TEXT
)
""")

# Inserindo valores na tabela
cursor.execute("INSERT INTO produtos VALUES ('Paracetamol', 'Medley', 8.99, 50, '2026-03-15')")
cursor.execute("INSERT INTO produtos VALUES ('Dipirona', 'Neo Química', 5.50, 80, '2025-12-01')")
cursor.execute("INSERT INTO produtos VALUES ('Ibuprofeno', 'Bayer', 12.75, 30, '2026-07-22')")
cursor.execute("INSERT INTO produtos VALUES ('Amoxicilina', 'EMS', 18.20, 25, '2025-11-10')")
cursor.execute("INSERT INTO produtos VALUES ('Loratadina', 'Aché', 9.40, 40, '2026-05-30')")

# Enviando os dados
banco.commit()

# Mostrando os valores no terminal
cursor.execute("SELECT * FROM produtos")
print(cursor.fetchall())

# Fechando a conexão (opcional, mas recomendado)
banco.close()
