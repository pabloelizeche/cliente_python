import sys
import datetime
import configparser
import requests
from requests.structures import CaseInsensitiveDict

# Archivo de configuración
archivo_config = 'ConfigFile.properties'

# Variables globales
api_urls = {}

#######################################################
######  CARGA DE VARIABLES
#######################################################
def cargar_variables():
    global api_urls
    config = configparser.RawConfigParser()
    config.read(archivo_config)

    api_urls = {
        "empleados": {
            "listar": config.get('SeccionApi', 'api_empleados_url_listar'),
            "crear": config.get('SeccionApi', 'api_empleados_url_crear')
        },
        "empresas": {
            "listar": config.get('SeccionApi', 'api_empresas_url_listar'),
            "crear": config.get('SeccionApi', 'api_empresas_url_crear')
        },
        "proyectos": {
            "listar": config.get('SeccionApi', 'api_proyectos_url_listar'),
            "crear": config.get('SeccionApi', 'api_proyectos_url_crear')
        }
    }

#######################################################
######  FUNCIONES GENERALES
#######################################################
def listar(tipo):
    headers = CaseInsensitiveDict()
    headers["Accept"] = "application/json"
    headers["Content-Type"] = "application/json"

    url = api_urls[tipo]["listar"]
    r = requests.get(url, headers=headers)

    print(f"\n--- Listado de {tipo} ---")
    if r.status_code == 200:
        listado = r.json()
        if len(listado) == 0:
            print("No hay registros.")
        else:
            for item in listado:
                print(item)
    else:
        print(f"Error {r.status_code}: {r.text}")

def crear_empleado():
    id_empleado = int(input("Ingrese ID Empleado: "))
    nombre = input("Ingrese nombre: ")
    cargo = input("Ingrese cargo: ")

    datos = {
        "idEmpleado": id_empleado,
        "nombre": nombre,
        "cargo": cargo
    }
    enviar_creacion("empleados", datos)

def crear_empresa():
    id_empresa = int(input("Ingrese ID Empresa: "))
    nombre = input("Ingrese nombre: ")
    direccion = input("Ingrese dirección: ")

    datos = {
        "idEmpresa": id_empresa,
        "nombre": nombre,
        "direccion": direccion
    }
    enviar_creacion("empresas", datos)

def crear_proyecto():
    id_proyecto = int(input("Ingrese ID Proyecto: "))
    nombre = input("Ingrese nombre del proyecto: ")
    descripcion = input("Ingrese descripción: ")

    datos = {
        "idProyecto": id_proyecto,
        "nombre": nombre,
        "descripcion": descripcion
    }
    enviar_creacion("proyectos", datos)

def enviar_creacion(tipo, datos):
    headers = CaseInsensitiveDict()
    headers["Accept"] = "application/json"
    headers["Content-Type"] = "application/json"

    url = api_urls[tipo]["crear"]
    r = requests.post(url, headers=headers, json=datos)

    if 200 <= r.status_code < 300:
        print(f"✅ {tipo.capitalize()} creado exitosamente.")
    else:
        print(f"❌ Error {r.status_code}: {r.text}")

#######################################################
######  MENÚ PRINCIPAL
#######################################################
def menu():
    print("\n===== CLIENTE SoftPY =====")
    print("1. Listar empleados")
    print("2. Crear empleado")
    print("3. Listar empresas")
    print("4. Crear empresa")
    print("5. Listar proyectos")
    print("6. Crear proyecto")
    print("7. Salir")
    print("==========================")

    opcion = input("Seleccione una opción: ")

    if opcion == '1':
        listar("empleados")
    elif opcion == '2':
        crear_empleado()
    elif opcion == '3':
        listar("empresas")
    elif opcion == '4':
        crear_empresa()
    elif opcion == '5':
        listar("proyectos")
    elif opcion == '6':
        crear_proyecto()
    elif opcion == '7':
        print("Saliendo del cliente...")
        sys.exit(0)
    else:
        print("Opción inválida.")


#######################################################
######  MAIN
#######################################################
if __name__ == "__main__":
    print("Iniciando cliente SoftPY -", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    cargar_variables()

    while True:
        menu()
