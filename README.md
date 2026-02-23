#  Sistema de Gestión de Inventarios Mejorado

## Descripción

Este proyecto consiste en un sistema de gestión de inventarios desarrollado en Python.  
La aplicación funciona en consola y permite gestionar productos, almacenando la información en un archivo de texto (`inventario.txt`) para mantener la persistencia de datos.

El sistema implementa manejo de excepciones para garantizar robustez ante errores como archivos inexistentes, problemas de permisos o datos corruptos.

##  Estructura del Proyecto

Inventario/
│
├── main.py
├── inventario.txt
├── README.md
│
├── modelos/
│ ├── producto.py
│
└── servicios/
├── inventario.py

---

##  Cómo Ejecutar el Programa

1. Abrir una terminal en la carpeta raíz del proyecto.
2. Ejecutar el siguiente comando:

```bash
python main.py

Usar el menú interactivo para gestionar el inventario.

## Funcionalidades

Añadir producto

Eliminar producto

Actualizar producto

Buscar producto por nombre

Listar inventario completo


## Manejo de Excepciones Implementado

El sistema controla los siguientes errores:

FileNotFoundError
Si el archivo no existe, se crea automáticamente.

PermissionError
Si no hay permisos de lectura o escritura, se muestra un mensaje y el programa no se detiene inesperadamente.

Archivo corrupto
Si alguna línea del archivo no cumple el formato esperado, se ignora y se informa al usuario.

Errores de tipo (ValueError)
Se controlan cuando el usuario introduce datos numéricos inválidos.

## Principios Aplicados

Encapsulamiento (atributos privados en la clase Producto)

Uso de getters y setters

Separación de responsabilidades (modelo y servicio)

Manejo robusto de archivos

Código organizado y documentado

## Pruebas Realizadas

Creación automática del archivo si no existe.

Persistencia tras cerrar y volver a ejecutar el programa.

Eliminación y actualización con guardado automático.

Inserción de líneas corruptas en el archivo.

Simulación de errores de permisos.

## Autor

Fernanda Vaca

Desarrollo de aplicaciones resilientesGuardado automático en archivo

Carga automática al iniciar el programa
