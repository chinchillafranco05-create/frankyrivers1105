from decimal import Decimal, InvalidOperation
from typing import Dict, List, Optional, Any


def _parsear_precio(precio_valor: Any) -> Decimal:
    try:
        limpio = str(precio_valor).replace("$", "").replace(",", "").strip()
        valor = Decimal(limpio)
        if not valor.is_finite() or valor < 0:
            raise ValueError("Precio inválido")
        return valor
    except (InvalidOperation, ValueError):
        raise ValueError(f"Formato de precio no válido: {precio_valor}")


def _validar_id(producto_id: Any) -> bool:
    return isinstance(producto_id, int) and not isinstance(producto_id, bool)


def _obtener_catalogo() -> list[dict]:
    from frontend.ui import obtener_productos
    return obtener_productos()


def obtener_producto_por_id(producto_id: Any) -> Optional[dict]:
    if not _validar_id(producto_id):
        return None
    for p in _obtener_catalogo():
        if p.get("id") == producto_id:
            return p
    return None


class Carrito:
    def __init__(self):
        self._items: Dict[int, int] = {}

    def agregar(self, producto_id: Any, cantidad: int = 1) -> dict:
        if not _validar_id(producto_id):
            return {"ok": False, "error": "ID de producto inválido"}
        producto = obtener_producto_por_id(producto_id)
        if not producto:
            return {"ok": False, "error": "Producto no encontrado"}
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            return {"ok": False, "error": "Cantidad inválida"}
        try:
            _parsear_precio(producto["precio"])
        except (KeyError, ValueError):
            return {"ok": False, "error": "Precio inválido"}

        self._items[producto_id] = self._items.get(producto_id, 0) + cantidad
        return {"ok": True, "producto_id": producto_id, "cantidad": self._items[producto_id]}

    def actualizar_cantidad(self, producto_id: Any, cantidad: int) -> dict:
        if not _validar_id(producto_id):
            return {"ok": False, "error": "ID de producto inválido"}
        if producto_id not in self._items:
            return {"ok": False, "error": "Producto no está en el carrito"}
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            return {"ok": False, "error": "La cantidad debe ser un entero mayor que cero"}
        self._items[producto_id] = cantidad
        return {"ok": True, "producto_id": producto_id, "cantidad": cantidad}

    def eliminar(self, producto_id: Any) -> dict:
        if not _validar_id(producto_id):
            return {"ok": False, "error": "ID de producto inválido"}
        if producto_id not in self._items:
            return {"ok": False, "error": "Producto no está en el carrito"}
        del self._items[producto_id]
        return {"ok": True, "producto_id": producto_id}

    def obtener_items(self) -> List[dict]:
        items = []
        for pid, cantidad in self._items.items():
            producto = obtener_producto_por_id(pid)
            if not producto:
                continue
            precio_unitario = _parsear_precio(producto["precio"])
            subtotal = precio_unitario * cantidad
            items.append({
                "id": pid,
                "nombre": producto["nombre"],
                "precio_unitario": str(precio_unitario),
                "precio_formateado": f"${precio_unitario:,.2f}",
                "cantidad": cantidad,
                "subtotal": str(subtotal),
                "subtotal_formateado": f"${subtotal:,.2f}",
                "imagen": producto.get("imagen"),
            })
        return items

    def obtener_total(self) -> Decimal:
        total = Decimal("0.00")
        for pid, cantidad in self._items.items():
            producto = obtener_producto_por_id(pid)
            if not producto:
                continue
            precio_unitario = _parsear_precio(producto["precio"])
            total += precio_unitario * cantidad
        return total

    def obtener_total_formateado(self) -> str:
        return f"${self.obtener_total():,.2f}"

    def obtener_contador(self) -> int:
        return sum(self._items.values())

    def esta_vacio(self) -> bool:
        return len(self._items) == 0

    def limpiar(self) -> None:
        self._items.clear()


_carritos: Dict[str, Carrito] = {}


def _obtener_sesion_id(page: Any) -> str:
    if page is None:
        return "default"
    try:
        if hasattr(page, "session") and page.session and getattr(page.session, "id", None):
            return str(page.session.id)
    except RuntimeError:
        pass
    if hasattr(page, "session_id") and page.session_id:
        return str(page.session_id)
    return f"obj_{id(page)}"


def obtener_carrito(page: Any) -> Carrito:
    sesion_id = _obtener_sesion_id(page)
    if sesion_id not in _carritos:
        _carritos[sesion_id] = Carrito()
    return _carritos[sesion_id]


def agregar_al_carrito(page: Any, producto_id: Any, cantidad: int = 1) -> dict:
    carrito = obtener_carrito(page)
    return carrito.agregar(producto_id, cantidad)


def actualizar_cantidad_carrito(page: Any, producto_id: Any, cantidad: int) -> dict:
    carrito = obtener_carrito(page)
    return carrito.actualizar_cantidad(producto_id, cantidad)


def eliminar_del_carrito(page: Any, producto_id: Any) -> dict:
    carrito = obtener_carrito(page)
    return carrito.eliminar(producto_id)


def ver_carrito(page: Any) -> dict:
    carrito = obtener_carrito(page)
    return {
        "items": carrito.obtener_items(),
        "total": carrito.obtener_total_formateado(),
        "contador": carrito.obtener_contador(),
        "vacio": carrito.esta_vacio(),
    }


def limpiar_carrito(page: Any) -> None:
    carrito = obtener_carrito(page)
    carrito.limpiar()