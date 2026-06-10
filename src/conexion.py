import os

API_KEY= os.getenv("API_KEY")


def conectar():
    if API_KEY is None:
        print("Error: La API_KEY de entornO. pOR FAVOR, configurE.")
    else:
        print("API_KEY cargada correctamente desde variable de entorno.")

if __name__ == "__main__":
    conectar()


#    API_KEY = "demo_api_key_no_real_1234567890"

#    def conectar():
#        print("Conectando a la base de datos con la API_KEY:", API_KEY)

#    if __name__ == "__main__":
#        conectar()