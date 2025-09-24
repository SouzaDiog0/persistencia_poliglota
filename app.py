import streamlit as st
import pandas as pd

from services.consultas import (
    listar_estados,
    listar_cidades_por_estado,
    inserir_local,
    buscar_locais_por_cidade,
    buscar_locais_proximos,
    excluir_local_por_id
)

st.set_page_config(page_title="GeoApp", layout="wide")
st.title("🌍 GeoApp - Consulta Geográfica com MongoDB + SQLite")

# ----------------------------- CADASTRO -----------------------------
st.sidebar.header("📌 Cadastro de Local")
with st.sidebar.form("form_local"):
    nome_local = st.text_input("Nome do local")
    descricao = st.text_area("Descrição")
    latitude = st.number_input("Latitude", format="%.6f")
    longitude = st.number_input("Longitude", format="%.6f")

    estados = listar_estados()
    estado_opcoes = {nome: id for id, nome in estados}
    estado_nome = st.selectbox("Estado", list(estado_opcoes.keys()))
    estado_id = estado_opcoes[estado_nome]

    cidades = listar_cidades_por_estado(estado_id)
    cidade_nome = st.selectbox("Cidade", [c[1] for c in cidades])

    if st.form_submit_button("Cadastrar"):
        inserir_local(nome_local, cidade_nome, latitude, longitude, descricao)
        st.success("Local cadastrado com sucesso!")

# ----------------------------- CONSULTA POR CIDADE -----------------------------
st.markdown("## 🔍 Consulta por Cidade")

estado_nome_cidade = st.selectbox("Estado para consulta", list(estado_opcoes.keys()), key="estado_consulta")
estado_id_cidade = estado_opcoes[estado_nome_cidade]
cidades = listar_cidades_por_estado(estado_id_cidade)
cidade_nome_consulta = st.selectbox("Cidade para consulta", [c[1] for c in cidades], key="cidade_consulta")

locais = buscar_locais_por_cidade(cidade_nome_consulta)
if locais:
    st.success(f"{len(locais)} locais encontrados para {cidade_nome_consulta}")
    df = pd.DataFrame([{
        "Nome": l["nome_local"],
        "Descrição": l["descricao"],
        "Latitude": l["coordenadas"]["latitude"],
        "Longitude": l["coordenadas"]["longitude"]
    } for l in locais])
    st.dataframe(df)
    st.map(df[["Latitude", "Longitude"]].rename(columns={"Latitude": "lat", "Longitude": "lon"}))
else:
    st.warning("Nenhum local encontrado.")

# ----------------------------- CONSULTA POR PROXIMIDADE -----------------------------
st.markdown("---")
st.markdown("## 📍 Consulta por Proximidade")

col1, col2, col3 = st.columns(3)
with col1:
    lat_ref = st.number_input("Latitude de referência", format="%.6f", value=-7.11532)
with col2:
    lon_ref = st.number_input("Longitude de referência", format="%.6f", value=-34.861)
with col3:
    raio_km = st.number_input("Raio em km", min_value=1, max_value=100, value=10)

if st.button("Buscar locais próximos"):
    proximos = buscar_locais_proximos(lat_ref, lon_ref, raio_km)
    if proximos:
        df_proximos = pd.DataFrame([{
            "Nome": l["nome_local"],
            "Cidade": l["cidade"],
            "Distância (km)": l["distancia_km"],
            "Latitude": l["coordenadas"]["latitude"],
            "Longitude": l["coordenadas"]["longitude"]
        } for l in proximos])
        st.success(f"{len(proximos)} locais encontrados em até {raio_km} km")
        st.dataframe(df_proximos)
        st.map(df_proximos.rename(columns={"Latitude": "lat", "Longitude": "lon"}))
    else:
        st.warning("Nenhum local encontrado nesse raio.")

# ----------------------------- EXCLUSÃO -----------------------------
st.markdown("---")
st.markdown("## 🗑️ Exclusão de Local por ID")

locais_para_excluir = buscar_locais_por_cidade(cidade_nome_consulta)

if locais_para_excluir:
    opcoes_exclusao = [
        f"{l['nome_local']} ({str(l['_id'])})" for l in locais_para_excluir
    ]
    selecionado = st.selectbox("Selecione o local a excluir", opcoes_exclusao)
    id_escolhido = selecionado.split("(")[-1].strip(")")

    if st.button("Excluir este local"):
        sucesso = excluir_local_por_id(id_escolhido)
        if sucesso:
            st.success("✅ Local excluído com sucesso!")
            st.experimental_rerun()  # Atualiza a interface
        else:
            st.error("❌ Falha ao excluir o local.")
else:
    st.info("Nenhum local disponível para exclusão.")
