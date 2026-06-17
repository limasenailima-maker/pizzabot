import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)

cursor = conn.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS pizzabot")
cursor.execute("USE pizzabot")

cursor.execute("""
CREATE TABLE IF NOT EXISTS pedidos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome_cliente VARCHAR(100) NOT NULL,
    telefone VARCHAR(30) NOT NULL,
    endereco VARCHAR(255) NOT NULL,
    tamanho VARCHAR(50) NOT NULL,
    sabor VARCHAR(100) NOT NULL,
    borda VARCHAR(100),
    observacoes TEXT,
    data_pedido TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

print("Banco e tabela criados com sucesso!")

cursor.close()
conn.close()