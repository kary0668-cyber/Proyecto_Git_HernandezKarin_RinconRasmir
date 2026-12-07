#-- MiBolsillo - Control de Gastos
Descripcion del proyecto

MiBolsillo es un proyecto que realizamos con python para llevar un control de gastos. La idea es poder registrar los gastos, consultar los que ya hemos guardado y conocer cuanto dinero se ha gastado. El proyecto se realizó como ejercicio de trabajo colaborativo con Git y GitHub.

**Repositorio público:** [Proyecto Git – Hernández y Rincón](https://github.com/kary0668-cyber/Proyecto_Git_HernandezKarin_RinconRasmir)

---

## Integrantes y responsabilidades

| Integrante | Rol | Actividades |
|---|---|---|
| **Karin Hernández** | Estudiante A | Estructura inicial del proyecto, menú principal y módulo `registrar_gasto.py`. |
| **Rasmir Eduardo Rincón** | Estudiante B | Módulos `listar_gastos.py` y `total_gastos.py`, y apoyo en la integración y validaciones. |

## Estructura y descripción de archivos

El proyecto está organizado en varios archivos, cada uno cumple una función importante para que MiBolsillo funcione correctamente. El archivo main.py contiene el menú principal, registrar_gasto.py permite ingresar y guardar los gastos, listar_gastos.py muestra los gastos registrados y total_gastos.py calcula el total gastado. También contamos con base_datos.json, donde se almacena la información, .gitignore, que evita subir archivos innecesarios, y README.md, donde explicamos el proyecto.

## Trabajo colaborativo en ramas 

Se trabajó con ramas independientes para organizar los cambios y luego integrarlos en la rama principal.
```cdm
- `main`: versión principal del proyecto.
```
```cdm
- `feature/registrar-gasto`: trabajo de Karin en el registro de gastos.
```
```cdm
- `feature/listar-total`: trabajo de Eduardo en la consulta y el cálculo de gastos.
```
```cdm
- `fix/validar-valor`: rama utilizada para realizar ajustes de validación.
```


## Clonacion del repositorio

Eduardo clonó el repositorio desde GitHub para tener una copia del proyecto en su equipo y comenzar a trabajar de manera independiente.

![Clonacion de repositorio](imagenes/01_Clonacion_reporte.jpeg)

### Creación y publicación de la rama de Eduardo

Después de clonar el repositorio, Eduardo creó la rama feature/listar-total y cambió a ella para desarrollar sus funciones. Posteriormente, publicó la rama en GitHub mediante el comando git push, permitiendo compartir sus avances.

### Creacion de rama

![Creación de rama](imagenes/02_creacion_rama.jpeg)

### Publicación de rama de Eduardo

![Publicación de rama de Eduardo](imagenes/03_push_rama_eduardo.jpeg)

## Comandos de Git utilizados

Durante el desarrollo del proyecto utilizamos diferentes comandos de Git para administrar el repositorio, trabajar en equipo y guardar los avances.

### 1. Inicio y conexión del repositorio
```cdm
- `git init`: inicializa un repositorio Git en el proyecto.
```
```cdm
- `git clone URL`: descarga una copia del repositorio desde GitHub.
```
```cdm
- `git remote add origin URL`: conecta el repositorio local con GitHub.
```

### 2. Creación y manejo de ramas
```cdm
- `git checkout -b nombre-rama`: crea una rama nueva y cambia a ella.
```
```cdm
- `git branch`: permite consultar las ramas disponibles.
```
```cdm
- `git branch -d nombre-rama`: elimina una rama local que ya fue integrada.
```

### 3. Guardar los cambios
```cdm
- `git add archivo`: prepara los archivos modificados.
```
```cdm
- `git commit -m "mensaje"`: guarda los cambios con una descripción.
```
### 4. Sincronización con GitHub
```cdm
- `git push origin nombre-rama`: publica los cambios de una rama en GitHub.
```
```cdm
- `git pull origin nombre-rama`: descarga e integra los cambios de una rama remota.
```

### 5. Integración y recuperación de cambios
```cdm
- `git merge nombre-rama`: integra los cambios de otra rama en la rama actual.
```
```cdm
- `git revert ID_COMMIT`: crea un nuevo commit para revertir los cambios de uno anterior.
```
## Commits y publicación de cambios

Los cambios se prepararon con `git add`, se guardaron con `git commit` y se publicaron con `git push`.

![Commit del menú principal](imagenes/04_commit.jpeg)

## Resolución de conflictos

Durante la integración de las ramas se presentaron conflictos en `main.py` y `registrar_gasto.py`. Se revisaron las diferencias entre los cambios de cada integrante antes de conservar la versión integrada.

### Conflicto en `main.py`

En este archivo se revisaron los cambios del menú y las importaciones de los módulos. Se conservaron las importaciones necesarias para conectar el registro, el listado y el total de gastos, y se dejó un solo encabezado para evitar duplicaciones.

### Menú antes del conflicto
![Menú antes del conflicto](imagenes/05_antes_de_conflicto.jpeg)

### conflicto en el menú
![Comparación del conflicto en main.py](imagenes/06_conflicto_main.jpeg)


### ¿Por qué se eligieron resolver el conflicto con Accept Incoming Change (Aceptar cambio entrante):?

Se conservaron los fragmentos que permitían integrar correctamente las funciones de ambos integrantes y mantener las validaciones sin duplicar código. Se descartaron las partes repetidas o incompatibles para dejar una única versión funcional de cada bloque.

### revertir en `registrar_gasto.py`

El comando `git revert ID_COMMIT` permite deshacer los efectos de un commit creando otro commit que registra la reversión, sin eliminar el historial anterior.

![Haciendo revert](imagenes/07_haciendo_git_revert.jpeg)

![Publicación de cambios en la rama principal](imagenes/08_publicacion_main_y_historial.jpeg)

![validacion errores](imagenes/09_validacion_errores.jpeg)

![revert](imagenes/10_revert.jpeg)
