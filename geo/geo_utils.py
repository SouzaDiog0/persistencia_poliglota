from math import radians, sin, cos, sqrt, atan2

# Distância entre dois pontos (em km)
def calcular_distancia(lat1, lon1, lat2, lon2):
    R = 6371  # raio da Terra em km
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c

# Buscar locais próximos
def locais_proximos(db_mongo, lat_ref, lon_ref, raio_km):
    locais = db_mongo['locais'].find()
    proximos = []

    for local in locais:
        coord = local.get('coordenadas', {})
        if 'latitude' in coord and 'longitude' in coord:
            dist = calcular_distancia(lat_ref, lon_ref, coord['latitude'], coord['longitude'])
            if dist <= raio_km:
                local['distancia_km'] = round(dist, 2)
                proximos.append(local)

    return sorted(proximos, key=lambda l: l['distancia_km'])
