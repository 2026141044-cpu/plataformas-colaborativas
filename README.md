# Plataformas colaborativas: ejemplo con Git y GitHub Actions

**Actividad:** Herramientas Tecnológicas para Ingeniería – Semana 13  
**Objetivo:** demostrar control de versiones, ramas, Pull Requests, pruebas automáticas y publicación de una versión.

## 1. Descripción
Este ejemplo calcula el área y el perímetro de un rectángulo. Es pequeño a propósito: permite que los cuatro integrantes practiquen cambios, revisión y pruebas sin depender de servicios externos.

## 2. Requisitos
- Python 3.10 o superior.
- Git instalado.
- Cuenta de GitHub.

## 3. Ejecutar el programa
En una terminal, dentro de esta carpeta:

```bash
python main.py
```

El programa solicita base y altura, valida que sean números positivos y muestra el área y el perímetro.

## 4. Ejecutar las pruebas
```bash
python -m unittest discover -s tests -v
```

## 5. Automatización
El archivo `.github/workflows/tests.yml` ejecuta las pruebas al hacer `push` a `main` y al abrir o actualizar un Pull Request dirigido a `main`. En GitHub, el resultado aparece en la pestaña **Actions** y en la comprobación del Pull Request.

## 6. Distribución del trabajo sugerida
Reemplacen los nombres de ejemplo por los nombres reales:

| Integrante | Rama sugerida | Aporte |
|---|---|---|
| Integrante 1 | `feature/validacion` | Validación de entradas |
| Integrante 2 | `feature/perimetro` | Cálculo del perímetro |
| Integrante 3 | `feature/pruebas` | Pruebas unitarias |
| Responsable/coordinador | `feature/documentacion` | README y revisión |

## 7. Flujo de trabajo
1. La rama `main` contiene la versión estable.
2. Cada persona crea su propia rama `feature/...`.
3. Realiza un cambio pequeño y lo registra con `git add` y `git commit`.
4. Publica la rama en GitHub.
5. Abre un Pull Request hacia `main`.
6. Otro integrante revisa el cambio y deja comentarios si corresponde.
7. Se espera que las pruebas automáticas terminen correctamente antes de integrar.
8. Después de integrar y verificar el proyecto, se crea el tag `v0.1.0`.

## 8. Crear el release v0.1.0
En GitHub: **Releases → Draft a new release**. Como etiqueta escribe `v0.1.0`, selecciona `main` como destino, agrega el título `Primera versión funcional` y publica el release cuando el equipo haya comprobado el resultado.

## 9. Seguridad
No se necesitan contraseñas, tokens ni claves API para este ejemplo. No agreguen archivos `.env`, contraseñas o datos personales al repositorio. El archivo `.gitignore` excluye archivos locales habituales, pero no reemplaza la revisión antes de publicar.

## 10. Integrantes y evidencias
- Integrantes: [completar].
- URL pública del repositorio: [pegar enlace después de crearlo].
- Pull Requests: [pegar enlaces].
- Release: [pegar enlace].
- Evidencias: captura de ramas, Pull Requests, ejecución correcta de Actions y release publicado.

## Integrantes del equipo
- Alexander Sandro Mauricio Palpa
- Carlos Antonio Condor Vargas
- [TERCER INTEGRANTE: completar]
## Trabajo colaborativo

Este proyecto permite practicar el uso de Git y GitHub.
Los integrantes pueden realizar cambios, revisar aportes
y trabajar mediante ramas y solicitudes de extracción.
**Curso:** Herramientas Tecnológicas para Ingeniería
**Docente:** Ing. Enrique Huaylinos Gonzales
