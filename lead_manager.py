import sqlite3

def iniciar_base_datos():
    conexion = sqlite3.connect('richost_leads.db')
    cursor = conexion.cursor()
    
    # Creamos las tablas (si no existen)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Empresas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            pais TEXT,
            sitio_web TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Contactos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            empresa_id INTEGER,
            nombre_contacto TEXT NOT NULL,
            telefono TEXT,
            email TEXT,
            FOREIGN KEY (empresa_id) REFERENCES Empresas (id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Servicios_Interesados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            empresa_id INTEGER,
            servicio TEXT NOT NULL,
            estado TEXT DEFAULT 'Pendiente',
            FOREIGN KEY (empresa_id) REFERENCES Empresas (id)
        )
    ''')
    
    conexion.commit()
    conexion.close()

def insertar_prospecto(nombre_empresa, pais, web, nombre_contacto, telefono, email, servicio):
    conexion = sqlite3.connect('richost_leads.db')
    cursor = conexion.cursor()
    
    # 1. Insertar la empresa
    cursor.execute('INSERT INTO Empresas (nombre, pais, sitio_web) VALUES (?, ?, ?)', 
                   (nombre_empresa, pais, web))
    empresa_id = cursor.lastrowid # Obtenemos el ID asignado automáticamente
    
    # 2. Insertar el contacto vinculado a esa empresa
    cursor.execute('INSERT INTO Contactos (empresa_id, nombre_contacto, telefono, email) VALUES (?, ?, ?, ?)',
                   (empresa_id, nombre_contacto, telefono, email))
    
    # 3. Insertar el servicio interesado
    cursor.execute('INSERT INTO Servicios_Interesados (empresa_id, servicio) VALUES (?, ?)',
                   (empresa_id, servicio))
    
    conexion.commit()
    conexion.close()
    print(f"--> Prospecto de '{nombre_empresa}' guardado con éxito.")

def consultar_leads_pendientes():
    conexion = sqlite3.connect('richost_leads.db')
    cursor = conexion.cursor()
    
    # Una consulta avanzada (JOIN) para unir las tres tablas y filtrar por 'Pendiente'
    query = '''
        SELECT e.nombre, c.nombre_contacto, c.telefono, s.servicio, s.estado
        FROM Empresas e
        JOIN Contactos c ON e.id = c.empresa_id
        JOIN Servicios_Interesados s ON e.id = s.empresa_id
        WHERE s.estado = 'Pendiente'
    '''
    cursor.execute(query)
    resultados = cursor.fetchall()
    conexion.close()
    return resultados

if __name__ == "__main__":
    # Asegurar que las tablas existan
    iniciar_base_datos()
    
    print("\n--- REGISTRANDO LEADS DE PRUEBA ---")
    # Insertamos dos prospectos reales para tu nicho (Agencias de marketing o tiendas)
    insertar_prospecto("Guanare Digital", "Venezuela", "guanaredigital.com", "Carlos Mendoza", "+584120000000", "carlos@mail.com", "Automatización n8n")
    insertar_prospecto("Nexus Marketing", "México", "nexusagency.mx", "Alejandra Ruiz", "+525550000000", "ale@nexus.mx", "SaaS Backend")
    
    print("\n--- CONSULTANDO PROSPECTOS PENDIENTES ---")
    pendientes = consultar_leads_pendientes()
    
    for lead in pendientes:
        print(f"Empresa: {lead[0]} | Contacto: {lead[1]} | Tel: {lead[2]} | Servicio: {lead[3]} | Estado: {lead[4]}")