# Productos Django REST framework

Desarrollar un microservicio en Django REST Framework que permita la gestión de productos mediante 
una API RESTful. El sistema debe exponer endpoints para crear, leer, actualizar y eliminar productos, y 
debe funcionar en un entorno Docker.

## Cómo instalar
1. Clonar el repositorio
2. Crear un entorno virtual con los comandos para windows `python -m venv venv` y `.\venv\Scripts\activate`
3. Instalar las dependencias con el comando `pip install -r requirements.txt`

## Ejecutar
- Usar el comando `python manage.py runserver` para probarlo localmente sin docker

## Uso con Docker
- Construir imagen: `docker build -t products .`
- Ejecutar contenedor para iniciar pruebas: `docker run -p 8000:8000 products`

## Uso Docker compose
- Ejecutar en la raiz: `docker-compose up --build`

## Migraciones
- Crear las migraciones: `python manage.py makemigrations`

- Ejecutar en la raiz: `python manage.py migrate`

## Correr Pruebas
- Para correr las pruebas poner en la terminal `python manage.py test`

## Endpoints

- GET    | /api/productos/        | Lista todos los productos|
- POST   | /api/productos/        | Crea un nuevo producto  |
- GET    | /api/productos/{id}/   | Obtiene un producto por ID|
- PUT    | /api/productos/{id}/   | Actualiza un producto por ID|
- DELETE | /api/productos/{id}/   | Elimina un producto por ID|

### Ejemplo para crear los productos en postman

POST http://127.0.0.1:8000/api/productos/

- en body, raw:
```json, (Formato)
{
  "nombre": "Coca",
  "descripcion": "Refresco",
  "precio": 20.5,
  "disponible": true
}
```
### Ejemplo para borrar los productos

DELETE http://127.0.0.1:8000/api/productos/1

### Ejemplo para Actualizar los productos en postman

PUT http://127.0.0.1:8000/api/productos/1

- en body, raw:
```json, (Formato)
{
  "nombre": "Pepsi",
  "descripcion": "Refresco",
  "precio": 2.5,
  "disponible": false
}
```

### Ejemplo para listar los productos en postman

GET http://127.0.0.1:8000/api/productos/


### Ejemplo para un producto en especifico en postman

GET http://127.0.0.1:8000/api/productos/1
