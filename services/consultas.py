from db.conexao import conectar_sqlite, conectar_mongo
from geo.geo_utils import locais_proximos
from bson import ObjectId  # Necessário para deletar por _id


# 🔹 1. Listar estados e cidades do SQLite
def listar_estados():
    conn = conectar_sqlite()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome FROM estados")
    estados = cursor.fetchall()
    conn.close()
    return estados

def listar_cidades_por_estado(estado_id):
    conn = conectar_sqlite()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome FROM cidades WHERE estado_id = ?", (estado_id,))
    cidades = cursor.fetchall()
    conn.close()
    return cidades


# 🔹 2. Inserir um novo local no MongoDB
def inserir_local(nome_local, cidade, latitude, longitude, descricao):
    db_mongo = conectar_mongo()
    local = {
        "nome_local": nome_local,
        "cidade": cidade,
        "coordenadas": {
            "latitude": latitude,
            "longitude": longitude
        },
        "descricao": descricao
    }
    db_mongo['locais'].insert_one(local)
    return True


# 🔹 3. Buscar locais por nome de cidade
def buscar_locais_por_cidade(cidade_nome):
    db_mongo = conectar_mongo()
    return list(db_mongo['locais'].find({"cidade": cidade_nome}))


# 🔹 4. Buscar locais próximos a uma coordenada
def buscar_locais_proximos(lat, lon, raio_km):
    db_mongo = conectar_mongo()
    return locais_proximos(db_mongo, lat, lon, raio_km)


# 🔹 5. Excluir local por ID (_id do MongoDB)
def excluir_local_por_id(local_id):
    db_mongo = conectar_mongo()
    try:
        resultado = db_mongo['locais'].delete_one({"_id": ObjectId(local_id)})
        return resultado.deleted_count > 0
    except Exception as e:
        print(f"Erro ao excluir local: {e}")
        return False
