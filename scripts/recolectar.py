import json
from datetime import datetime, timezone

def obtener_productos():
    """
    Aquí se colocan las fuentes públicas (APIs abiertas o tiendas que permitan lectura).
    Por ahora incluye datos base para que pruebes que todo el flujo funciona de punta a punta.
    """
    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return [
        {
            "id": "p1",
            "nombre": "Samsung Galaxy A55 5G 128GB",
            "precio": 9990.00,
            "moneda": "L.",
            "tienda": "Jetstereo (Ejemplo)",
            "ciudad": "Honduras",
            "url": "https://www.jetstereo.com",
            "actualizado": ahora
        },
        {
            "id": "p2",
            "nombre": "Samsung Galaxy A55 5G 128GB",
            "precio": 9750.00,
            "moneda": "L.",
            "tienda": "Diunsa (Ejemplo)",
            "ciudad": "Honduras",
            "url": "https://www.diunsa.hn",
            "actualizado": ahora
        },
        {
            "id": "p3",
            "nombre": "Samsung Smart TV 50\" 4K UHD",
            "precio": 11495.00,
            "moneda": "L.",
            "tienda": "La Curacao (Ejemplo)",
            "ciudad": "Honduras",
            "url": "https://www.lacuracaonline.com/honduras/",
            "actualizado": ahora
        },
        {
            "id": "p4",
            "nombre": "Aceite Motul 20W50 4T",
            "precio": 245.00,
            "moneda": "L.",
            "tienda": "Repuestos El Centro",
            "ciudad": "Santa Cruz de Yojoa",
            "url": "https://www.google.com/maps/search/Repuestos+El+Centro+Santa+Cruz+de+Yojoa",
            "actualizado": ahora
        }
    ]

def main():
    productos = obtener_productos()
    data = {
        "ultima_actualizacion": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "total": len(productos),
        "productos": productos
    }
    with open("productos.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Actualizado productos.json con {len(productos)} productos.")

if __name__ == "__main__":
    main()
