import json

def procesar_pedidos_granate():
    print("--- GRANATE DELIVERY ENGINE ---")
    print("Leyendo pedidos entrantes de la tienda...\n")
    
    # Simulación de los pedidos que llegan a la tienda Granate
    pedidos_brutos = [
        {"pedido_id": 101, "cliente": "Maria Rivas", "zona": "Centro", "tipo_envio": "Regular", "monto": 45.0},
        {"pedido_id": 102, "cliente": "Jose Linarez", "zona": "Mesa de Cavacas", "tipo_envio": "Express", "monto": 25.0},
        {"pedido_id": 103, "cliente": "Ana Colmenarez", "zona": "Los Próceres", "tipo_envio": "Regular", "monto": 110.0}, # Cliente de alto valor
        {"pedido_id": 104, "cliente": "Luis Peraza", "zona": "Centro", "tipo_envio": "Express", "monto": 30.0}
    ]
    
    pedidos_prioritarios = []
    pedidos_estandar = []
    
    # Lógica de Negocio: Clasificación por urgencia y valor
    for pedido in pedidos_brutos:
        # Si es Express O el monto es mayor a $100, va a la fila prioritaria
        if pedido["tipo_envio"] == "Express" or pedido["monto"] >= 100.0:
            pedido["estado_logistica"] = "CRÍTICO - Despachar de inmediato"
            pedidos_prioritarios.append(pedido)
        else:
            pedido["estado_logistica"] = "Estándar - Ruta normal"
            pedidos_estandar.append(pedido)
            
    # Mostrar la hoja de ruta optimizada para el repartidor
    print("=== HOJA DE RUTA OPTIMIZADA ===")
    print("\n[FASE 1: ENVIOS PRIORITARIOS]")
    for p in pedidos_prioritarios:
        print(f"ID: {p['pedido_id']} | Cliente: {p['cliente']} | Zona: {p['zona']} | Razón: {p['estado_logistica']}")
        
    print("\n[FASE 2: ENVIOS ESTÁNDAR]")
    for p in pedidos_estandar:
        print(f"ID: {p['pedido_id']} | Cliente: {p['cliente']} | Zona: {p['zona']} | Razón: {p['estado_logistica']}")

if __name__ == "__main__":
    procesar_pedidos_granate()