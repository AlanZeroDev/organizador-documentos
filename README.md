# Organizador de Documentos

Herramienta en Python para automatizar la clasificación de archivos PDF en carpetas según su contenido (facturas, CVs, contratos, etc.).

---

## Funcionalidades

* Clasificación automática de archivos PDF
* Detección por palabras clave en el nombre
* Creación automática de carpetas
* Manejo de archivos duplicados (no sobrescribe)
* Registro en consola de archivos procesados

---

## Tecnologías utilizadas

* Python
* pathlib
* shutil

---

## Uso

1. Clonar el repositorio:

```
git clone https://github.com/tu_usuario/tu_repo.git
```

2. Ejecutar el script:

```
python main.py
```

---

## Configuración

Las reglas de clasificación pueden modificarse en el código:

* Facturas → "factura", "invoice"
* CVs → "cv", "curriculum"
* Contratos → "contrato"

---

## Ejemplo

Antes:

```
Desktop/
  factura_123.pdf
  cv_juan.pdf
  contrato_empresa.pdf
```

Después:

```
Desktop/
  Facturas/
  CVs/
  Contratos/
```

---

## Objetivo

Este proyecto fue desarrollado como práctica de automatización de tareas administrativas utilizando Python, con el objetivo de reducir trabajo manual en la organización de documentos.

---

## Próximas mejoras

* Soporte para otros tipos de archivos (V1.2)
* Configuración externa mediante JSON (V1.3)
* Ejecución por línea de comandos (CLI) (V1.4)
* Interfaz gráfica (V2.0)

---

## Autor
AlanZeroDev
Proyecto desarrollado como parte del aprendizaje en programación y automatización de procesos.

