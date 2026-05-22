# UASS Franchise Test

Módulo desarrollado para Odoo Community Edition como parte de una evaluación técnica/práctica.

Este proyecto implementa un módulo personalizado llamado `uass_franchise_test`, encargado de gestionar estructuras jerárquicas de carreras y calcular automáticamente la sede/filial administrativa correspondiente a un estudiante mediante un sistema de prioridades en cascada.

La solución fue desarrollada siguiendo los requerimientos base del documento proporcionado, incorporando además validaciones adicionales orientadas a buenas prácticas, integridad lógica y mantenibilidad del sistema.

A modo de no desviarme mucho de la guia del pdf realice cambios minimos desviandome de la guia pdf a modo de mantener la integridad y consistencia de los datos.

---

# Funcionalidades Principales

## Modelos Personalizados

El módulo define los siguientes modelos:

- `uass.franchise`
- `uass.course`
- `uass.student`

---

# Lógica de Asignación de Filial

El campo `computed_franchise_id` se calcula automáticamente utilizando `@api.depends(...)` y se almacena físicamente en base de datos (`store=True`).

La resolución de la filial sigue el siguiente orden de prioridad:

1. Filial de la Carrera Padre
2. Filial de la Carrera Propia
3. Filial de Admisión
4. Vacío (`False`)

---

# Ejemplo de Funcionamiento

## Carrera Padre

```text
Ingeniería Informática
Filial: San Lorenzo
```

## Carrera Hija

```text
Ingeniería Informática - Turno Noche
Padre: Ingeniería Informática
Filial: Limpio
```

## Estudiante

```text
Mathias Villamayor
Carrera: Ingeniería Informática - Turno Noche
Filial de Admisión: Horqueta
```

## Resultado

```text
Computed Franchise = San Lorenzo
```

Debido a que la filial de la carrera padre posee la mayor prioridad.

---

# Validaciones Adicionales Implementadas

Aunque no eran requeridas explícitamente en el documento original, se agregaron validaciones adicionales para mejorar la coherencia lógica y prevenir configuraciones inválidas.

---

## 1. Prevención de Auto-Referencia

Una carrera no puede ser su propio padre.

Ejemplo inválido:

```text
Ingeniería Informática -> parent = Ingeniería Informática
```

---

## 2. Restricción de Profundidad Jerárquica

Solo se permite un nivel de jerarquía.

Permitido:

```text
Carrera Padre -> Carrera Hija
```

No permitido:

```text
A -> B -> C
```

Esto evita complejidad recursiva innecesaria y estructuras ambiguas.

---

## 3. Restricción de Inscripción en Carreras Padre

Si una carrera contiene carreras hijas, no se permite asignar estudiantes directamente a la carrera padre.

Esto separa conceptualmente:

- Carreras organizativas/base
- Carreras operativas/inscriptibles

Ejemplo:

```text
Ingeniería Informática
├── Ingeniería Informática - Turno Noche
├── Ingeniería Informática - Virtual
```

Los estudiantes deben inscribirse en las carreras derivadas y no en la carrera raíz.

---

# Decisiones Técnicas

## ¿Por qué `parent_id` se mantuvo opcional?

El documento original menciona explícitamente escenarios donde una carrera puede no poseer una carrera padre.

Por ese motivo:

```python
parent_id = fields.Many2one(..., required=False)
```

se mantuvo intencionalmente como opcional.

Las carreras raíz funcionan como estructuras organizativas/base, mientras que las carreras hijas representan variantes operativas e inscriptibles.

---

## Programación Defensiva

Se implementaron validaciones previas de nulidad para evitar:

- `AttributeError`
- accesos inválidos encadenados
- errores en el cálculo automático

Ejemplo:

```python
if (
    record.course_id
    and record.course_id.parent_id
    and record.course_id.parent_id.franchise_id
):
```

---

# Endpoint JSON Público

El módulo expone un endpoint HTTP público:

```text
/uass/test/students
```

Método:

```text
GET
```

Autenticación:

```text
Public
```

---

# Ejemplo Real de Respuesta JSON

```json
[
    {
        "id": 1,
        "student_name": "Mathias Villamayor",
        "course_name": "Ingeniería Informática - Turno Noche",
        "computed_franchise_name": "San Lorenzo"
    },
    {
        "id": 4,
        "student_name": "Diego Riveros",
        "course_name": "Kinesiología",
        "computed_franchise_name": "San Lorenzo"
    },
    {
        "id": 5,
        "student_name": "Alexis Zelada",
        "course_name": "carrera sin padre",
        "computed_franchise_name": "San Lorenzo"
    },
    {
        "id": 6,
        "student_name": "Sandra Sanabria",
        "course_name": "carrera sin franchise",
        "computed_franchise_name": "Horqueta"
    },
    {
        "id": 7,
        "student_name": "Gustavo Lublin",
        "course_name": "carrera sin franchise",
        "computed_franchise_name": null
    }
]
```

---

# Instalación del Proyecto

## Requisitos

- Docker Desktop
- Odoo Community Edition 15+
- PostgreSQL

---

# Ejecución con Docker

## 1. Clonar repositorio

```bash
git clone https://github.com/LitPicante/UassOdooTest.git
cd uass_odoo_test
```

---

## 2. Levantar contenedores

```bash
docker compose up -d
```

---

## 3. Abrir Odoo

```text
http://localhost:8069
```

---

## 4. Activar modo desarrollador

```text
Settings -> Developer Mode
```

---

## 5. Actualizar lista de Apps

```text
Apps -> Update Apps List
```

---

## 6. Instalar módulo

Buscar:

```text
UASS Franchise Test
```

Luego presionar:

```text
Install
```

---

# Estructura del Módulo

```text
uass_franchise_test/
│
├── models/
├── views/
├── controllers/
├── security/
├── __manifest__.py
└── README.md
```

---

# Estrategia de Commits

El repositorio fue organizado utilizando commits pequeños y funcionales en lugar de un único commit masivo.

Los commits fueron separados por responsabilidad:

- modelos
- vistas
- seguridad
- controladores
- validaciones
- correcciones

Esto mejora:

- legibilidad
- mantenibilidad
- trazabilidad
- calidad de revisión

---

# ¿Por qué los commits fueron escritos en inglés?

Los mensajes de commit fueron escritos intencionalmente en inglés siguiendo estándares internacionales y convenciones semánticas ampliamente utilizadas en proyectos colaborativos.

Ejemplos:

```text
feat: add hierarchical course integrity constraints
fix: add utf-8 charset to json api response
docs: add installation and api documentation
```

Esto mejora consistencia, mantenibilidad y alineación con flujos de trabajo profesionales reales.

---

# Observaciones Finales

El objetivo de esta implementación no fue únicamente cumplir los requerimientos funcionales del documento, sino también demostrar:

- programación defensiva
- buenas prácticas ORM en Odoo
- arquitectura modular limpia
- validaciones de integridad jerárquica
- mantenibilidad
- organización del flujo Git
- exposición clara de API
- capacidad de análisis funcional

---