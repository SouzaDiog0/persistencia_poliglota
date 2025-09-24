import sqlite3

conn = sqlite3.connect("geoapp.db")
cursor = conn.cursor()

# Criar tabela de estados
cursor.execute("""
CREATE TABLE IF NOT EXISTS estados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL
)
""")

# Criar tabela de cidades
cursor.execute("""
CREATE TABLE IF NOT EXISTS cidades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    estado_id INTEGER,
    FOREIGN KEY (estado_id) REFERENCES estados (id)
)
""")

# Dados de exemplo
cursor.execute("INSERT OR IGNORE INTO estados (id, nome) VALUES (1, 'Paraíba')")
cursor.execute("INSERT OR IGNORE INTO cidades (id, nome, estado_id) VALUES (1, 'João Pessoa', 1)")

conn.commit()
conn.close()
print("SQLite inicializado com sucesso!")
