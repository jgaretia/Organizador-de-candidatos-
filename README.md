# Organizador de Candidatos

Script en Python para gestionar candidatos de un proceso de selección: filtrar por estado, contar por puesto y generar un resumen. Nace de mi experiencia trabajando en RRHH, donde este tipo de tareas se hacían a mano o con herramientas no-code — aquí lo resuelvo con código propio.

## Qué hace

- Lee candidatos desde un archivo CSV
- Filtra candidatos por estado (Entrevista, Pendiente, Descartado)
- Cuenta cuántos candidatos hay por puesto
- Genera un resumen legible en consola

## Cómo usarlo

1. Clona el repositorio
2. Asegúrate de tener un archivo `proyectoreal.csv` con las columnas `nombre,puesto,estado`
3. Ejecuta:

```bash
python proyecto1.py
```

## Ejemplo de salida
total candidatos: 4
Backoffice: 2
Comercial: 2
##
## Próximos pasos

- Manejo de errores para datos incompletos o mal formateados
- Exportar el resumen a un archivo