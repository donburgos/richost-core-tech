import json
import time

def ejecutar_mock_scraper():
    print("Iniciando Richost Scraper Pro...")
    print("Extrayendo datos de fuentes web públicas objetivo...")
    time.sleep(2) # Simulamos el tiempo de carga de la web
    
    # Datos simulados (mock data) simulando que el scraper entró a la web
    # y extrajo la información de manera estructurada
    datos_extraidos = [
        {
            "empresa": "TecnoSoluciones Guanare",
            "pais": "Venezuela",
            "sitio_web": "tecnosolucionesg.com",
            "contacto": "Pedro Perez",
            "telefono": "+584141234567",
            "email": "contacto@tecnosolucionesg.com",
            "servicio_interesado": "Automatización n8n"
        },
        {
            "empresa": "Inmobiliaria Express",
            "pais": "México",
            "sitio_web": "inmobiliariaexpress.mx",
            "contacto": "Martha Gomez",
            "telefono": "+525559876543",
            "email": "martha@inmobiliariaex.mx",
            "servicio_interesado": "SaaS Backend"
        },
        {
            "empresa": "Alpha Gym",
            "pais": "España",
            "sitio_web": "alphagym.es",
            "contacto": "Juan Carlos",
            "telefono": "+34611223344",
            "email": "info@alphagym.es",
            "servicio_interesado": "Lead Manager"
        }
    ]
    
    # El objetivo clave: Guardar los resultados en un JSON limpio
    nombre_archivo = "leads_extraidos.json"
    
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        json.dump(datos_extraidos, archivo, indent=4, ensure_ascii=False)
        
    print(f"\n[ÉXITO] Se han extraído {len(datos_extraidos)} prospectos correctamente.")
    print(f"Resultados guardados en el archivo: {nombre_archivo}")

if __name__ == "__main__":
    ejecutar_mock_scraper()