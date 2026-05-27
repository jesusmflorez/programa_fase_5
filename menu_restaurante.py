# ============================================================
#  Problema 2 – Gestión de precios con promoción en menú
# ============================================================

# ── Matriz del menú: [Nombre, Categoría, Precio Base] ───────
menu = [
    ["Lomo Saltado",      "Plato Principal", 32000],
    ["Pasta Alfredo",     "Plato Principal", 28000],
    ["Ensalada César",    "Entrada",         15000],
    ["Sopa de Tomate",    "Entrada",         12000],
    ["Jugo de Naranja",   "Bebida",           8000],
    ["Tiramisú",          "Postre",          18000],
    ["Filete de Res",     "Plato Principal", 45000],
    ["Limonada Cerezada", "Bebida",           9500],
]

# ── Parámetros de la promoción ───────────────────────────────
CATEGORIA_OBJETIVO = "Plato Principal"
UMBRAL_PRECIO      = 25000   # Solo aplica si precio base > este valor
DESCUENTO          = 0.15    # 15 %


# ── Módulo / función principal ───────────────────────────────
def calcular_precio_final(nombre, categoria, precio_base,
                           categoria_objetivo, umbral, descuento):
    """
    Calcula el precio final de un producto aplicando una promoción.

    Parámetros:
        nombre           (str)   – Nombre del producto.
        categoria        (str)   – Categoría del producto.
        precio_base      (float) – Precio antes del descuento.
        categoria_objetivo(str)  – Categoría que activa el descuento.
        umbral           (float) – Precio mínimo para aplicar descuento.
        descuento        (float) – Porcentaje de descuento (0.15 = 15 %).

    Retorna:
        float – Precio final (con o sin descuento).
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - descuento)   # aplica descuento
    return precio_base                          # mantiene precio base


# ── Salida formateada ────────────────────────────────────────
def mostrar_menu(menu, categoria_objetivo, umbral, descuento):
    ancho = 62
    print("=" * ancho)
    print(f"  MENÚ CON PROMOCIÓN  |  Categoría: {categoria_objetivo}")
    print(f"  Descuento {int(descuento*100)}% si Precio Base > ${umbral:,.0f}")
    print("=" * ancho)
    print(f"{'Producto':<22} {'Categoría':<18} {'Base':>9} {'Final':>9}")
    print("-" * ancho)

    for nombre, categoria, precio_base in menu:
        precio_final = calcular_precio_final(
            nombre, categoria, precio_base,
            categoria_objetivo, umbral, descuento
        )
        marca = " ✓" if precio_final < precio_base else "  "
        print(f"{nombre:<22} {categoria:<18} "
              f"${precio_base:>8,.0f} ${precio_final:>8,.0f}{marca}")

    print("=" * ancho)
    print("  ✓ = Descuento aplicado")
    print("=" * ancho)


# ── Punto de entrada ─────────────────────────────────────────
if __name__ == "__main__":
    mostrar_menu(menu, CATEGORIA_OBJETIVO, UMBRAL_PRECIO, DESCUENTO)
