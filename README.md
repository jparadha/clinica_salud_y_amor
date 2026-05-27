# Clínica Salud y Amor 🏥

Sistema desarrollado en Python para el registro de pacientes y cálculo automático de costos asociados a estudios de Nutrición y Estética.

## Descripción

Este programa permite registrar pacientes de manera interactiva desde consola, calcular el costo total de los estudios solicitados y aplicar descuentos automáticos según el monto acumulado.

El sistema fue desarrollado utilizando funciones en Python para mejorar la organización y reutilización del código.

## Funcionalidades

* Registro de pacientes.
* Ingreso de estudios de Nutrición y Estética.
* Cálculo automático de costos.
* Aplicación de descuentos.
* Formato de moneda en pesos chilenos (CLP).
* Validación de datos numéricos.
* Repetición del proceso para múltiples pacientes.

## Tecnologías utilizadas

* Python 3

## Estructura del programa

El sistema utiliza las siguientes funciones:

### `calcular_total()`

Calcula el costo total según la cantidad de estudios ingresados.

### `calcular_descuento()`

Aplica un descuento del 20% cuando el total supera los $80.000 CLP.

### `formato_clp()`

Da formato a los valores monetarios utilizando pesos chilenos.

## Ejemplo de funcionamiento

```bash
 Clínica Salud y Amor

Registro de paciente

Ingrese nombre del paciente: Andrea

Cantidad de estudios de Nutrición ($10.000 c/u): 5
Cantidad de estudios de Estética ($5.000 c/u): 8

Resumen del Paciente:
Paciente: Hideo 
Total sin descuento: $90.000 CLP
Descuento aplicado: $18.000 CLP
Total a pagar: $72.000 CLP
```

## Autor

Proyecto académico desarrollado para práctica de programación en Python.
