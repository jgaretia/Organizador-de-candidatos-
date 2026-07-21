import csv

#candidatos = [
#   {"nombre": "Ana", "puesto": "Backoffice", "estado": "Entrevista"},
 # {"nombre": "Luis", "puesto": "Comercial", "estado": "Pendiente"},
 #   {"nombre": "Marta", "puesto": "Backoffice", "estado": "Descartado"},
#   {"nombre": "Pedro", "puesto": "Comercial", "estado": "Entrevista"},
#Antigua lista 
with open("proyectoreal.csv", newline="", encoding ="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    candidatos = list(lector)

def filtrar_por_estado(candidatos, estado):
    resultado = []
    for candidato in candidatos:
        if candidato["estado"] == estado:
            resultado.append(candidato)
    return resultado       
entrevistas =filtrar_por_estado(candidatos, "Entrevista")
print(entrevistas)

def contar_por_puesto(candidatos):
    conteo = {}
    for candidato in candidatos:
        if candidato["puesto"] in conteo:
            conteo[candidato["puesto"]] += 1
        else:
            conteo[candidato["puesto"]] = 1
    return conteo

resultado = contar_por_puesto(candidatos)
print(resultado)

def mostrar_resumen(candidatos):
    total = len(candidatos)
    por_puesto = contar_por_puesto(candidatos)
    print(f"total candidatos: {total}")
    for puesto in por_puesto:
        print(f"{puesto}: {por_puesto[puesto]}")

mostrar_resumen(candidatos)
