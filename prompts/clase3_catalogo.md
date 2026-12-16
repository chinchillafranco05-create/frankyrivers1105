# Prompt Pulido — Catálogo de Productos (Clase 3)

## Objetivo
Implementar la vista de **Catálogo de productos** en `frontend/` reutilizando exclusivamente el módulo de `backend/` existente como única fuente de datos. Mostrar todos los productos en una **cuadrícula adaptable** sin scroll vertical interno, sin altura fija y sin tarjetas cortadas, compatible con el scroll principal de la página.

---

## Instrucciones obligatorias (reglas COA)

### 1. Lectura y confirmación
Lee `AGENTS.md` completo y confirma:
> "He leído AGENTS.md y aplicaré las 16 reglas permanentes de COA."

### 2. Verificación de entorno (Regla 16.A)
- Comprueba `requirements.txt` y ejecuta `python -m pip show flet` para confirmar **Flet 1.0.5**.
- Si la versión difiere, **detente e informa** antes de continuar.

### 3. Respaldo previo en Git (Regla 8 / Control de versiones)
- Verifica que el árbol de Git esté limpio o respaldado (`git status`).
- Si hay cambios sin guardar, informa al usuario antes de tocar código.
- **No hagas commits ni push automáticos.**

### 4. Contrato de datos ANTES de la UI (Reglas 1, 2, 6, 11)
- Identifica en `backend/` la función/estructura que devuelve **todos los productos**.
- Documenta: nombre de la función, formato de retorno (lista de dicts/objetos), campos esperados (id, nombre, precio, imagen, etc.), y comportamiento si está vacía o falta un campo.
- Define qué ocurre con 1-2 ítems (evitar estiramiento/deformación de tarjetas).
- **No construyas la vista hasta tener esto claro.**

### 5. Implementación de la cuadrícula (Reglas 2, 9, 10, 16.C-D)
- **Prioriza una alternativa sencilla y compatible con el scroll principal de la página**:
  - `ResponsiveRow` (recomendado)
  - `Row` con `wrap=True`
  - Componente equivalente verificado en la versión instalada (`dir`, `hasattr`, `inspect`).
- **Evita `GridView`** salvo que demuestres con introspección que no corta tarjetas ni rompe el scroll del padre.
- Sin altura fija, sin scroll vertical interno, tarjetas completas siempre visibles.

### 6. Reutilización y separación (Reglas 6, 7, 11)
- Usa componentes existentes en `frontend/` si los hay.
- No dupliques lógica de obtención de datos; llámala desde `backend/`.
- Mantén la vista en `frontend/`, sin lógica de negocio.

### 7. Comprobaciones técnicas acotadas (Reglas 9, 16.E)
- Sintaxis, importaciones, disponibilidad de componentes, compatibilidad de parámetros, construcción de controles **sin iniciar la app**.
- No abras navegador ni servidor.
- Agrupa verificaciones en una sola pasada.

### 8. Entrega y cierre (Reglas 13, 15, 16.G)
- Lista archivos/funciones/líneas modificadas.
- Indica valores personalizables (colores, tamaños, textos) y dónde están.
- Resumen de comprobaciones técnicas realizadas + resultados.
- Comprobaciones manuales pendientes (visual: el estudiante abre la app).
- Problemas/limitaciones si los hay.
- Cierra con:
  > "He consultado AGENTS.md y respetado las 16 reglas permanentes de desarrollo de COA."
  + resultado de compatibilidad Flet 1.0.5.

---

## Alcance explícito (Reglas 3, 4, 5 - YAGNI)
**Solo:** vista de catálogo + cuadrícula adaptable + conexión a backend existente.
**Fuera de alcance (no implementar):** búsqueda, filtros, paginación, carrito, SQLite, auth, APIs externas, optimizaciones no pedidas.

---

## Notas para el agente
- Si `backend/` no expone la función necesaria, **detente e informa** qué falta (no la inventes).
- Si `ResponsiveRow`/`Row(wrap=True)` no existen en la versión instalada, usa introspección para encontrar el equivalente y documéntalo.
- Mantén el código legible para estudiantes: nombres descriptivos, sin abstracciones innecesarias.