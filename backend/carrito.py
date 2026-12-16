from decimal import Decimal, InvalidOperation
from typing import Dict, List, Optional, Any


def _parsear_precio(precio_str: str) -> Decimal:
    try:
        limpio = precio_str.replace("$", "").replace(",", "").strip()
        valor = Decimal(limpio)
        if valor < 0 or not valor.is_finite():
            raise ValueError("Precio inválido")
        return valor
    except (InvalidOperation, ValueError):
        raise ValueError(f"Formato de precio no válido: {precio_str}")


def _validar_id(producto_id: Any) -> bool:
    if isinstance(producto_id, bool):
        return False
    if isinstance(producto_id, int):
        return True
    if isinstance(producto_id, str) and producto_id.isdigit():
        return True
    return False


def _normalizar_id(producto_id: Any) -> int:
    if isinstance(producto_id, int):
        return producto_id
    return int(producto_id)


def _obtener_catalogo():
    from frontend.ui import obtener_productos
    return obtener_productos()


def _obtener_producto_por_id(producto_id: int) -> Optional[dict]:
    for p in _obtener_catalogo():
        if p["id"] == producto_id:
            return p
    return None


class Carrito:
    def __init__(self):
        self._items: Dict[int, int] = {}

    def agregar(self, producto_id: Any, cantidad: int = 1) -> dict:
        if not _validar_id(producto_id):
            return {"ok": False, "error": "ID de producto inválido"}
        pid = _normalizar_id(producto_id)
        producto = _obtener_producto_por_id(pid)
        if not producto:
            return {"ok": False, "error": "Producto no encontrado"}
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            return {"ok": False, "error": "Cantidad inválida"}
        precio = _parsear_precio(producto["precio"])
        if not precio.is_finite() or precio < 0:
            return {"ok": False, "error": "Precio inválido"}

        self._items[pid] = self._items.get(pid, 0) + cantidad
        return {"ok": True, "producto_id": pid, "cantidad": self._items[pid]}

    def actualizar_cantidad(self, producto_id: Any, cantidad: int) -> dict:
        if not _validar_id(producto_id):
            return {"ok": False, "error": "ID de producto inválido"}
        pid = _normalizar_id(producto_id)
        if pid not in self._items:
            return {"ok": False, "error": "Producto no está en el carrito"}
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad < 0:
            return {"ok": False, "error": "Cantidad inválida"}
        if cantidad == 0:
            del self._items[pid]
            return {"ok": True, "producto_id": pid, "cantidad": 0, "eliminado": True}
        self._items[pid] = cantidad
        return {"ok": True, "producto_id": pid, "cantidad": cantidad}

    def eliminar(self, producto_id: Any) -> dict:
        if not _validar_id(producto_id):
            return {"ok": False, "error": "ID de producto inválido"}
        pid = _normalizar_id(producto_id)
        if pid not in self._items:
            return {"ok": False, "error": "Producto no está en el carrito"}
        del self._items[pid]
        return {"ok": True, "producto_id": pid}

    def obtener_items(self) -> List[dict]:
        items = []
        for pid, cantidad in self._items.items():
            producto = _obtener_producto_por_id(pid)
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
        total = Decimal("0")
        for pid, cantidad in self._items.items():
            producto = _obtener_producto_por_id(pid)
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
    if hasattr(page, "session_id") and page.session_id:
        return str(page.session_id)
    if hasattr(page, "client_ip") and page.client_ip:
        return f"ip_{page.client_ip}"
    return "default"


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
