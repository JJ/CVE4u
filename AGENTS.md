# Directrices para el Agente en CVE4u

Este archivo define el contexto del dominio, el flujo de trabajo, las reglas de código limpio y los criterios de pruebas para trabajar en **CVE4u**.

## 1. Problema y contexto del dominio

**CVE4u** ayuda a jugadores y creadores de retos CTF (*Capture The Flag*) a trabajar con información pública de vulnerabilidades (CVEs) en lugar de buscar manualmente en NVD, CVE.org y bases de datos de exploits.

### Necesidades principales de los usuarios

- **Jugadores de CTF (`#65` / HU002):** Durante el reconocimiento (por ejemplo, `nmap -sV`), el jugador obtiene pistas parciales o completas sobre la máquina objetivo (sistema operativo, software/producto y versión). A veces solo se conoce el sistema operativo o el nombre del software sin versión, o la detección de versión es inexacta. CVE4u debe identificar qué CVEs aplican a esas pistas, distinguiendo **coincidencias exactas** de **posibles coincidencias** cuando las pistas son incompletas.
- **Creadores de retos CTF (`#66` / HU003):** Los creadores diseñan retos encadenando varias vulnerabilidades. CVE4u debe identificar **CVEs compatibles** (que afecten al mismo software en rangos de versiones solapados) y tener en cuenta los requisitos/privilegios de explotación (como `PR:N`, `PR:L`, `PR:H` del vector CVSS en `#125`) para que las cadenas sean válidas y resolubles.

### Conceptos clave del dominio (según la Wiki)

- **CVE:** *Common Vulnerabilities and Exposures* (`CVE-YYYY-NNNN...`), asignado por CNAs y almacenado en formato CVE JSON 5 (contenedores `cna` y opcionalmente `adp`).
- **NVD:** *National Vulnerability Database*, que enriquece los CVEs con puntuaciones CVSS, identificadores CWE y configuraciones CPE.
- **CPE:** *Common Platform Enumeration* (`cpe:2.3:<part>:<vendor>:<product>:<version>:...`), donde `part` es `a` (aplicación), `o` (sistema operativo) o `h` (hardware). Los nombres que muestran las herramientas (p. ej., `Apache httpd`) suelen diferir de los nombres CPE (`apache:http_server`) o de alias de producto en CPE (`a720r_firmware`).
- **Versiones de software y rangos:** Las versiones reales no siguen PEP 440 (`2.4.49`, `7.4p1`, `1.0.2k`, `5.4.0-42-generic`, `1:7.4p1-10+deb9u7`). Compararlas como cadenas o con `packaging.version` falla; requieren comparación por segmentos (estilo Debian) o según `versionType`, teniendo en cuenta los *backports* de distribuciones.
- **Estado de los rangos de versión:** Los rangos tienen límites inicial/final (inclusivos o exclusivos, o abiertos si faltan) y un estado (`affected`, `unaffected`, `unknown`), junto con el `defaultStatus` del producto.
- **CVSS y CWE:** Un mismo CVE puede tener varias puntuaciones CVSS de distintas versiones (`2.0`, `3.0`, `3.1`, `4.0`) que no coinciden entre sí; cada entrada tiene puntuación, vector completo y severidad opcional. CWE clasifica el tipo de debilidad (p. ej., CWE-22, CWE-78, CWE-89, CWE-94, CWE-287).

## 2. Flujo de trabajo y trazabilidad

Todo el trabajo sigue una cadena de trazabilidad estricta:

1. **Historias de Usuario (HU):** Recogen los problemas reales de los usuarios (`#65` HU002, `#66` HU003).
2. **Milestones:** Representan las metas del proyecto construidas a partir de las HUs:
   - `[M2] Domain model`: Modelos del dominio puros e inmutables en `src/cve4u/` (solo entidades y objetos valor, sin lógica de negocio ni acoplamiento al parseo de JSON).
   - `[M3] CVE matching logic`: Lógica de negocio usando los modelos de M2 para emparejar CVEs con las pistas del jugador y encontrar CVEs compatibles, respaldada por suites de tests automáticos con `pytest`.
3. **Issues:** Salen directamente de las HUs. Describen un problema concreto o una carencia **sin proponer la solución** (siguiendo `.github/ISSUE_TEMPLATE/ISSUE_TEMPLATE.md`).
4. **Código y Pull Requests:** **Todo código que se cree debe venir de una issue abierta, y toda issue debe salir de una HU.** Nunca se debe implementar funcionalidad no vinculada a una issue. Cada PR resuelve una issue (`Closes #<numero_issue>`), sigue `.github/PULL_REQUEST_TEMPLATE.md` y debe ser revisado.

## 3. Reglas y convenciones del repositorio

Seguir estrictamente [`docs/rules.md`](docs/rules.md) y [`docs/workflows.md`](docs/workflows.md):

- **Todo en inglés en el repositorio:** Todo el código, *docstrings*, comentarios, tests, documentación del proyecto, mensajes de commit, issues y PRs deben escribirse en **inglés**.
- **Ramas:** Nunca trabajar directamente en `main`. Usar una rama por issue con formato `<type>/<issue-number>-<short-description>` en minúsculas y con guiones (`feat`, `fix`, `docs`, `refactor`, `test`, `ci`, `chore`).
- **Commits:** Mensajes en inglés, en modo imperativo (`Add...`, `Fix...`) y con una primera línea breve que resuma el cambio.
- **Etiquetas y plantillas:** Clasificar issues y PRs con etiquetas de GitHub (`bug`, `documentation`, `enhancement`, `issue`, `user-stories`), nunca con prefijos en el título como `[Bug]` o `[Feat]`.
- **Revisiones y CI:** Los PRs requieren al menos **2 aprobaciones** (subir nuevos commits invalida aprobaciones anteriores), estar actualizados con `main` y pasar todos los checks de CI (`ruff`, `pytest`, `markdownlint-cli2`).
- **Verificación local:**
  - Sincronizar entorno: `uv sync --locked`
  - Linter de Python: `uv run ruff check .` (o `uv run poe lint`)
  - Tests: `uv run pytest` (o `uv run poe test`)
  - Linter de Markdown: `npx markdownlint-cli2` (o `uv run poe lint-md`)

## 4. Código limpio y programación funcional

- **Modelos del dominio inmutables:** Los modelos en `src/cve4u/` usan Pydantic `BaseModel` con `ConfigDict(frozen=True)`, una clase principal por módulo. Mantener los modelos de M2 libres de lógica de negocio.
- **Máximo 3 argumentos por función:** Las funciones y métodos deben recibir como máximo **3 parámetros**. Si hacen falta más datos, agruparlos en un objeto del dominio o value object cohesivo.
- **Baja complejidad ciclomática:** Evitar cadenas de `if`/`elif`/`else` y condicionales profundamente anidados. Mantener funciones pequeñas, de propósito único y planas usando retornos tempranos, tablas de búsqueda o expresiones declarativas.
- **Estilo funcional:** Priorizar funciones puras y primitivas funcionales frente a bucles imperativos y estado mutable:
  - Usar `map` (o expresiones generadoras) para transformar colecciones.
  - Usar `filter` para seleccionar elementos que cumplan un predicado.
  - Usar `functools.reduce` para plegar una secuencia de forma acumulativa (aplica la función al primer y segundo elemento, luego combina ese resultado con el tercero, y así sucesivamente).
  - Usar `any`, `all` y operaciones sobre tuplas o conjuntos para comprobaciones booleanas.
- **DRY (No repetir código):** No duplicar lógica; extraer funciones auxiliares puras, reutilizables y bien nombradas.

## 5. Criterios para los tests

Todo comportamiento y caso borde debe verificarse con tests automatizados en `tests/` (`test_*.py`) usando `pytest` y sentencias `assert` estándar:

- **DRY (*Don't Repeat Yourself*):** No repetir código en los tests. Usar *fixtures* de `pytest` para datos reutilizables y `@pytest.mark.parametrize` para probar múltiples casos de entrada/salida con una sola función de test.
- **SRP (*Single Responsibility Principle*):** Cada función de test debe comprobar **una única responsabilidad o comportamiento**, con un nombre descriptivo (`test_<que_verifica>`).
- **Principios FIRST:**
  - **Fast (Rápidos):** Usar objetos en memoria y *fixtures* fijos; nunca hacer peticiones de red reales ni E/S lenta en tests unitarios.
  - **Independent / Isolated (Independientes):** Los tests no deben compartir estado mutable ni depender del orden de ejecución.
  - **Repeatable (Repetibles):** Deben dar exactamente el mismo resultado en cualquier entorno y ejecución.
  - **Self-validating (Autovalidables):** Usar `assert` explícitos con resultado claro de éxito o fallo.
  - **Timely (Oportunos):** Escribir los tests junto con la implementación (cubriendo casos normales, valores límite, pistas vacías o incompletas y casos negativos).
- **Mínima ramificación en tests:** Evitar `if` y bucles complejos dentro de los tests (aumentan la complejidad ciclomática); apoyarse en `@pytest.mark.parametrize` y primitivas funcionales (`map`, `filter`, `reduce`, `all`, `any`).
