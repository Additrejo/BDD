# language: es
Característica: Carrito de compras
  Como cliente
  Quiero agregar y quitar productos de mi carrito
  Para saber cuánto debo pagar

  Escenario: Un carrito nuevo está vacío
    Dado un carrito vacío
    Entonces el total debe ser 0
    Y el carrito debe tener 0 artículos

  Escenario: Agregar un producto con varias unidades
    Dado un carrito vacío
    Cuando agrego 2 "Cuaderno" con precio 50
    Entonces el total debe ser 100
    Y el carrito debe tener 2 artículos

  Escenario: Agregar dos productos distintos
    Dado un carrito vacío
    Cuando agrego 1 "Mochila" con precio 300
    Y agrego 2 "Lápiz" con precio 20
    Entonces el total debe ser 340
    Y el carrito debe tener 3 artículos

  Escenario: Agregar el mismo producto dos veces suma las cantidades
    Dado un carrito vacío
    Cuando agrego 1 "Cuaderno" con precio 50
    Y agrego 1 "Cuaderno" con precio 50
    Entonces el carrito debe tener 2 artículos
    Y el total debe ser 100

  Escenario: Quitar un producto del carrito
    Dado un carrito vacío
    Cuando agrego 1 "Mochila" con precio 300
    Y agrego 2 "Lápiz" con precio 20
    Y quito "Mochila"
    Entonces el total debe ser 40

  Escenario: Descuento del 10% en compras de 1000 o más
    Dado un carrito vacío
    Cuando agrego 1 "Mochila" con precio 1000
    Entonces el total debe ser 900