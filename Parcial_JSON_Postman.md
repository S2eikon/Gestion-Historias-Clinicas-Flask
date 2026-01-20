# JSON de Prueba para Postman - Módulo de Cursos

## Endpoint: POST /cursos

### JSON para registrar un curso:

```json
{
  "codigo": "CUR-001",
  "nombre": "Programación Web",
  "duracion_horas": 40,
  "nivel": 2,
  "docente": {
    "nombre": "Juan Pérez",
    "correo": "juan.perez@academia.com"
  }
}
```

### Ejemplo adicional con nivel básico:

```json
{
  "codigo": "CUR-002",
  "nombre": "Introducción a la Programación",
  "duracion_horas": 30,
  "nivel": 1,
  "docente": {
    "nombre": "María González",
    "correo": "maria.gonzalez@academia.com"
  }
}
```

### Ejemplo adicional con nivel avanzado:

```json
{
  "codigo": "CUR-003",
  "nombre": "Arquitectura de Software Avanzada",
  "duracion_horas": 60,
  "nivel": 3,
  "docente": {
    "nombre": "Carlos Rodríguez",
    "correo": "carlos.rodriguez@academia.com"
  }
}
```

## Notas importantes:

- **nivel**: Debe ser 1 (básico), 2 (intermedio) o 3 (avanzado)
- **docente**: Debe ser un objeto con los campos "nombre" y "correo"
- **duracion_horas**: Debe ser un número entero
- **codigo**: Identificador único del curso (formato sugerido: CUR-XXX)

