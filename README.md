# 🛒 Portal de Productos E-Commerce - Svelte 5 Modernizado

Este proyecto es una aplicación web full-stack premium construida con **Svelte 5**, autenticación JWT, gestión de roles, carrito de compras, chat en vivo y un panel de administración avanzado.

## 🚀 Instalación y Ejecución

### Requisitos Previos
- Node.js (v18 o superior)
- MongoDB corriendo localmente (puerto 27017) o URI de MongoDB Atlas.

### 1. Configuración del Backend
Desde la raíz del proyecto:
1. Instala las dependencias: `npm install`
2. Configura `.env` o `config.js` con:
   ```env
   PORT=4000
   MONGO_URI=mongodb://localhost:27017/practica1
   JWT_SECRET=tu_secreto_seguro
   ```
3. Inicia: `npm run dev`

### 2. Configuración del Frontend
Desde la carpeta `client`:
1. Instala: `npm install`
2. Inicia: `npm run dev` (Disponible en [http://localhost:5173](http://localhost:5173))

## 🔑 Credenciales de Prueba
- **Admin**: `admin@admin.com` / `admin`
- **Usuario**: `prueba@prueba.com` / `user`

---

## ⚡ Svelte 5: Uso de Runas y Componentes

Este proyecto utiliza las nuevas APIs de Svelte 5 para una reactividad más eficiente y un código más limpio:

- **`$state()`**: Utilizado para el estado principal reactivo en módulos globales y componentes.
  - *Ubicación*: `auth.svelte.js`, `cart.svelte.js`, `toast.svelte.js`, `router.svelte.js` (Estado Global). `Products.svelte`, `Login.svelte`, `AdminPanel.svelte` (Estado Local).
- **`$derived()`**: Utilizado para valores calculados automáticamente.
  - *Ubicación*: `Navbar.svelte` (Cálculo del total de items del carrito y estado del usuario). `Products.svelte` (Filtros de búsqueda y precios).
- **`$effect()` / `$effect.root()`**: Sincronización y efectos secundarios.
  - *Ubicación*: `App.svelte` (Guardias de navegación). `cart.svelte.js` (Persistencia en localStorage). `Navbar.svelte` (Sincronización del tema).
- **`$props()`**: Comunicación declarativa entre componentes.
  - *Ubicación*: `ProductCard.svelte`, `ToastContainer.svelte`, `Navbar.svelte`. Se han sustituido los eventos clásicos por **callbacks** pasados como props (ej: `onAddToCart`, `onDelete`).

---

## 🛠️ Backend y Roles

El backend ofrece una combinación de API REST y GraphQL para diferentes funcionalidades:

### Endpoints principales (REST - `/api`)
- **Autenticación (`/auth`)**: `register`, `login`. (Acceso Público).
- **Productos (`/products`)**:
  - `GET /`: Listar productos. (**Rol: Invitado/User/Admin**).
  - `POST /`, `PUT /:id`, `DELETE /:id`: CRUD de productos. (**Rol: Admin**).
- **Usuarios (`/users`)**: `GET /`, `PUT /id/role`, `DELETE /id`. (**Rol: Admin**).
- **Chat (`/chat`)**: Rutas para envío de mensajes y señales de Socket.IO. (**Rol: User/Admin**).

### Pedidos (GraphQL - `/graphql`)
- **Mutation `createOrder`**: Crea un pedido restando stock. (**Rol: User/Admin**).
- **Query `myOrders`**: Lista pedidos del usuario logueado. (**Rol: User/Admin**).
- **Query `orders`**: Lista todos los pedidos de la base de datos. (**Rol: Admin**).

---

## ✨ Funcionalidades Premium
- **Glassmorphism UI**: Diseño basado en cristalinidad y desenfoque.
- **Tema Dinámico**: Selector Light/Dark persistente.
- **Chat Bot**: Indicador de escritura y respuestas automáticas.
- **Transiciones**: Fade-in/out en la navegación SPA.

---

## 🤖 Uso de Inteligencia Artificial como Soporte en el Desarrollo

Durante la fase de desarrollo del backend en FastAPI, se emplearon herramientas basadas en Inteligencia Artificial (LLMs) como apoyo a la programación. El objetivo principal no fue automatizar la creación del código, sino acelerar tareas repetitivas (boilerplate), descubrir dependencias óptimas y realizar consultas arquitectónicas. 

A lo largo de este proceso, se evidenció que la IA es una herramienta potente de asistencia, pero incapaz de sustituir el criterio de ingeniería y el diseño de la arquitectura.

### 1. Evolución y Refinamiento de Prompts
En las etapas iniciales, las peticiones a la IA tendían a ser genéricas (ej. *"Crea un backend en FastAPI con JWT"*). Esto resultó en respuestas excesivamente acopladas, donde la IA generaba un archivo `main.py` monolítico que mezclaba lógica de negocio, manipulación de base de datos y rutas HTTP. 

Para obtener código mantenible, fue necesario refinar los prompts aplicando ingeniería de software. Las peticiones evolucionaron a instrucciones arquitectónicas estrictas, limitando el alcance de la IA. Este enfoque guiado permitió aprovechar la velocidad de la IA para generar estructuras sintácticas sin comprometer el diseño del sistema.

### 2. Problemas Encontrados y Correcciones Manuales
La delegación excesiva en la IA reveló varios problemas típicos que exigieron auditoría e intervención manual continua:

*   **Falsos positivos en persistencia:** La IA tendía a generar consultas a base de datos (SQLAlchemy) directamente dentro de los Controladores/Routers. Aunque el código funcionaba en la ejecución inicial, violaba el Principio de Responsabilidad Única (SRP) y dificultaba el testing. Fue necesario refactorizar y mover manualmente estas llamadas a una capa de Repositorios genéricos.
*   **Gestión ineficiente de Sesiones:** En varias iteraciones, el código sugerido instanciaba la sesión de base de datos sin garantías de cierre ante excepciones (`DetachedInstanceError`). Se tuvo que corregir la inyección de dependencias (`Depends`) introduciendo bloques `try/finally` mediante generadores (`yield`) para evitar la fuga de conexiones (Connection Leaks).
*   **Problemas de Concurrencia con SQLite:** La IA omitió configuraciones específicas del framework, como el parámetro `check_same_thread=False` requerido al combinar SQLite con el manejo asíncrono de peticiones en FastAPI. Este tipo de errores silenciosos fueron identificados y corregidos mediante depuración manual.

### 3. La IA como copiloto, no como sustituto
En retrospectiva, la IA demostró ser excelente para la "traducción" de lógica funcional (ej. migrar la estructura de controladores de Express.js a FastAPI) y para la generación de código boilerplate (excepciones HTTP, mapeos de Pydantic). 

Sin embargo, decisiones críticas como la segregación en Arquitectura Limpia, la estrategia de protección de endpoints, el manejo global de excepciones centralizado para evitar fugas de datos, y el diseño del Patrón Repositorio, requirieron supervisión y diseño manual. El uso de la IA actuó como un catalizador de productividad, pero la responsabilidad del diseño del flujo de datos, la escalabilidad y la seguridad recayó íntegramente en el desarrollador.

---

### 📝 Prompts Utilizados

# Registro de prompts utilizados durante el desarrollo del backend

## Prompt 1 — Contexto inicial y revisión de la práctica anterior

Estoy empezando la segunda práctica y quiero reutilizar el frontend que hice en la práctica anterior con Svelte 5.

Te voy a pasar la documentación de la práctica y necesito que primero la revises bien para entender el contexto completo antes de generar código.

La idea es rehacer el backend en FastAPI manteniendo la compatibilidad con el frontend anterior, especialmente:
- endpoints
- estructura JSON
- autenticación
- lógica general de funcionamiento

Quiero que analices los requisitos y me digas cuál sería la mejor forma de estructurar el proyecto para que no quede todo mezclado en un único archivo.


---

## Prompt 2 — Primera idea de arquitectura

Necesito hacer un backend en FastAPI para una práctica de clase. Tiene usuarios y productos con login JWT.

No quiero hacer un archivo gigante con todo mezclado porque luego eso es imposible de mantener. ¿Qué estructura de carpetas me recomendarías?


---

## Prompt 3 — Duda sobre separación de responsabilidades

Vale esa estructura me gusta, pero no entiendo muy bien dónde debería ir la lógica de negocio.

Por ejemplo:
- login
- validación de usuarios
- comprobar si un usuario es admin
- generación de JWT

No sé si meter eso en las rutas o hacer otra capa.


---

## Prompt 4 — Primer problema con JWT

Estoy intentando hacer el login con JWT pero ahora mismo tengo todo dentro del router y queda bastante feo. Además algunas validaciones se repiten.

¿Hay alguna forma más limpia de organizar esto en FastAPI?


---

## Prompt 5 — Reutilización de autenticación

Me funciona el token JWT pero ahora mismo estoy validándolo manualmente en varias rutas y es un poco caos jajaja.

¿Cómo podría reutilizar esa lógica sin repetir código?


---

## Prompt 6 — Primeras dudas con SQLAlchemy

Tengo una duda con SQLAlchemy. Ahora mismo estoy haciendo consultas directamente desde las rutas pero creo que eso rompe bastante la separación de responsabilidades.

¿Merece la pena hacer repositorios aunque sea una práctica pequeña?


---

## Prompt 7 — Intentando separar repositories y services

He intentado separar repositories y services pero ahora siento que algunas cosas están demasiado repartidas y me estoy liando un poco.

¿Tienes algún ejemplo sencillo de cómo dividir:
- acceso a datos
- lógica de negocio
- validaciones

sin sobrecomplicar el proyecto?


---

## Prompt 8 — Validaciones

Las validaciones ahora mismo las estoy haciendo con ifs normales pero el profesor comentó usar Pydantic.

¿Eso realmente simplifica cosas o solo añade más archivos?


---

## Prompt 9 — Errores de validación

Vale acabo de probar Pydantic y sí está bastante mejor, pero los errores que devuelve FastAPI son un poco raros.

¿Se pueden personalizar o dejar más limpios?


---

## Prompt 10 — Manejo de excepciones

Estoy viendo que si falla algo en la base de datos cada ruta devuelve errores distintos y queda inconsistente.

¿Hay alguna forma de centralizar el manejo de excepciones?


---

## Prompt 11 — Refactor del backend

Ahora mismo el backend funciona pero revisándolo me estoy dando cuenta de que algunas rutas tienen demasiada lógica.

No sé hasta qué punto eso es normal o si debería mover más cosas a services.


---

## Prompt 12 — Problemas de código acoplado

Creo que al principio acepté demasiado código generado sin revisarlo mucho y ahora hay partes que funcionan pero están un poco acopladas.

Por ejemplo:
- consultas SQLAlchemy dentro de routers
- validaciones repetidas
- comprobaciones de roles copiadas

¿Qué sería lo más prioritario para refactorizar?


---

## Prompt 13 — Compatibilidad con el frontend anterior

Estoy intentando que el frontend siga funcionando exactamente igual que antes porque no quiero tocar Svelte ahora también jajaja.

¿La mejor forma es mantener el mismo contrato JSON aunque cambie completamente el backend?


---

## Prompt 14 — Duda sobre exceso de archivos

Una cosa que me está pasando es que cuanto más separo el código más archivos aparecen y ya no sé si estoy organizándolo mejor o simplemente fragmentándolo demasiado.

¿Dónde suele estar el equilibrio en FastAPI?


---

## Prompt 15 — Corrección de arquitectura

La IA me generó una versión donde prácticamente toda la lógica estaba dentro de los routers y aunque funcionaba era bastante difícil de leer.

Estoy intentando reorganizarlo para que:
- routers solo gestionen request/response
- services tengan lógica
- repositories acceso a datos

¿Eso tendría más sentido?


---

## Prompt 16 — Uso de schemas Pydantic

Acabo de darme cuenta de que estaba devolviendo directamente el modelo ORM en algunas respuestas y no sé si eso es buena idea o no.

¿Es mejor usar siempre schemas Pydantic?


---

## Prompt 17 — Revisión final del backend

El backend ya está bastante terminado pero quiero revisar si hay cosas que “funcionan” aunque realmente estén mal planteadas a nivel arquitectura.

¿Qué errores son típicos en proyectos FastAPI hechos deprisa?

---

## 🚫 Errores Comunes y Anti-Patrones Generados por la IA

Durante el uso de la IA, es común que devuelva soluciones rápidas que "funcionan" pero que a nivel de arquitectura y seguridad son perjudiciales. A continuación, se documentan los errores más típicos generados por la IA y cómo se corrigieron profesionalmente en este proyecto:

### 1. Lógica de Negocio y ORM dentro de los Routers
**Por qué es incorrecto:** La IA suele generar endpoints donde se consulta a la base de datos y se toman decisiones lógicas todo en el mismo sitio (`@app.post`). Esto viola el Principio de Responsabilidad Única (SRP) y hace imposible reutilizar la lógica o probarla sin hacer peticiones HTTP (Testing).
**Impacto Técnico:** Alto acoplamiento. Si se cambia la base de datos o se necesita crear un usuario desde un script interno, hay que duplicar el código.
**Cómo se corrigió:** Se extrajo el acceso a datos a los **Repositories** (`repositories/user_repository.py`) y la lógica a los **Services** (`services/user_service.py`). El Router quedó limpio, limitándose a recibir la petición, delegar en el servicio y devolver la respuesta.

### 2. Exposición Insegura de Modelos de Base de Datos (Passwords)
**Por qué es incorrecto:** A menudo la IA sugiere devolver directamente el objeto SQLAlchemy al final del router (`return db_user`). 
**Impacto Técnico:** Fuga de datos masiva. Si el modelo incluye el hash de la contraseña u otros campos internos, estos viajarán en el JSON al cliente, suponiendo una falla de seguridad crítica.
**Cómo se corrigió:** Se forzó el uso estricto de **Schemas Pydantic de salida** (`response_model=UserResponse`). Esto actúa como un filtro que elimina cualquier campo no declarado explícitamente en el Schema antes de enviar el JSON, protegiendo los datos sensibles.

### 3. Fuga de Conexiones de Base de Datos (Sesiones mal cerradas)
**Por qué es incorrecto:** La IA a veces sugiere instanciar `db = SessionLocal()` al principio del archivo o abrir la sesión sin capturar excepciones.
**Impacto Técnico:** Si ocurre un error (ej. validación fallida o conflicto), la sesión nunca se cierra. Tras unas cuantas peticiones, el pool de conexiones de SQLAlchemy se agota y el servidor se cae por completo.
**Cómo se corrigió:** Se utilizó el sistema de inyección de dependencias de FastAPI con un **generador y un bloque `finally`**:
```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close() # Se ejecuta SIEMPRE, haya error o no
```

### 4. Mala Validación y Manejo del JWT
**Por qué es incorrecto:** Se suele generar código que lee, decodifica y verifica el JWT en el cuerpo de cada ruta que lo necesite, lanzando errores en crudo (`jwt.ExpiredSignatureError`).
**Impacto Técnico:** Repetición masiva de código (violación DRY). Si la librería criptográfica o el secreto cambian, hay que modificar docenas de rutas. Además, devuelve errores 500 no controlados al cliente si falla la desencriptación.
**Cómo se corrigió:** Se creó una **Dependencia Centralizada** (`get_current_user`). El router solo requiere el parámetro `Depends(get_current_user)`, delegando toda la verificación criptográfica. Si el token falla, se levanta una excepción `UnauthorizedException` que el manejador global en `main.py` convierte en un elegante JSON con error 401.

### 5. Violación del Patrón Repositorio (Consultas Repetidas)
**Por qué es incorrecto:** La IA genera consultas `db.query(Model).filter(...)` esparcidas por los routers y los servicios de forma indiscriminada.
**Impacto Técnico:** Si mañana la tabla cambia de nombre o se altera una columna, hay que buscar y reemplazar sentencias SQL/SQLAlchemy por toda la aplicación.
**Cómo se corrigió:** Se implementó un **Generic Repository** (`repositories/base.py`). Todas las entidades heredan el CRUD estándar y las operaciones de base de datos están completamente aisladas en la carpeta `repositories`. Ni los servicios ni los routers importan objetos propios de SQLAlchemy (solo la sesión abstracta).
