CREATE SCHEMA ejercicio2;
SET search_path TO ejercicio2;

-- Se consideran las siguientes relaciones:
/*
producto= {codP, nombre, precioAct, nomR}
factura= {numF, fecha, cuilCli}
tiene= {codP, numF, precioVta, cantUni}
rubro= {nomR, condicionAlm}
*/

CREATE TABLE ejercicio2.rubro (
    nomR VARCHAR(50) PRIMARY KEY,
	condicionAlm VARCHAR(50)
);

CREATE TABLE ejercicio2.producto (
    codP INTEGER PRIMARY KEY,
    nombre VARCHAR(40),
	precioAct NUMERIC(10,2),
	nomR VARCHAR (50),
    FOREIGN KEY (nomR) 
	REFERENCES ejercicio2.rubro(nomR)
);


CREATE TABLE ejercicio2.factura (
    numF INTEGER PRIMARY KEY,
	fecha DATE,
	cuil VARCHAR(20)
    -- El importe total no se almacena porque es derivado
);

CREATE TABLE ejercicio2.tiene (
    codP INTEGER,
    numF INTEGER,
	precioVta NUMERIC(10,2),
    cantUni INTEGER,
    PRIMARY KEY (codP, numF),
	FOREIGN KEY (codP) REFERENCES ejercicio2.producto(codP),
    FOREIGN KEY (numF) REFERENCES ejercicio2.factura(numF)
);

-- Insertamos rubros
INSERT INTO ejercicio2.rubro (nomR, condicionAlm) VALUES
('Lácteos', 'Heladera 4°C a 8°C'),
('Bebidas', 'Lugar fresco y oscuro'),
('Secos', 'Lugar seco y ventilado'),
('Limpieza', 'Lejos de alimentos');

-- Insertamos productos
INSERT INTO ejercicio2.producto (codP, nombre, precioAct, nomR) VALUES
(1, 'Yogurt La Serenisima', 2800.00, 'Lácteos'), -- Para actualizar en consulta 9
(2, 'Gaseosa Cola 2L', 1800.00, 'Bebidas'),      -- Sin ventas, para eliminar en consulta 10
(3, 'Leche Entera 1L', 1200.00, 'Lácteos'),
(4, 'Agua Mineral 1.5L', 800.00, 'Bebidas'),
(5, 'Cerveza Rubia 1L', 2500.00, 'Bebidas'),
(6, 'Fideos Espagueti', 1100.00, 'Secos'),
(7, 'Detergente Lavavajillas', 1900.00, 'Limpieza');

-- Insertamos facturas
INSERT INTO ejercicio2.factura (numF, fecha, cuil) VALUES
(1001, '2023-05-12', '20-12345678-9'), -- Mayo 2023
(1002, '2023-05-25', '27-98765432-1'), -- Mayo 2023
(1003, '2023-08-10', '20-11112222-3'), -- 2023, pero no mayo
(1004, '2023-11-05', '23-55556666-9'), -- 2023, pero no mayo
(1005, '2024-01-15', '20-12345678-9'); -- 2024 (Fuera de los filtros temporales)

-- Insertamos tuplas a la relación "tiene"
INSERT INTO ejercicio2.tiene (codP, numF, precioVta, cantUni) VALUES
-- Factura 1001 (Mayo 2023: Mixta - Lácteos, Secos y Limpieza)
(1, 1001, 2500.00, 5),   -- Yogurt (Lácteos)
(3, 1001, 1100.00, 10),  -- Leche (Lácteos)
(6, 1001, 1000.00, 4),   -- Fideos (Secos)
(7, 1001, 1850.00, 1),   -- Detergente (Limpieza)

-- Factura 1002 (Mayo 2023: SOLO Bebidas para la Consulta 7)
(4, 1002, 750.00, 3),    -- Agua (Bebidas)
(5, 1002, 2400.00, 6),   -- Cerveza (Bebidas)

-- Factura 1003 (Agosto 2023: Mixta)
(1, 1003, 2600.00, 2),   -- Yogurt (Lácteos)
(4, 1003, 800.00, 5),    -- Agua (Bebidas)

-- Factura 1004 (Noviembre 2023: SOLO Bebidas para la Consulta 7)
(4, 1004, 800.00, 15),   -- Agua (Bebidas) -> Con esto el Agua será el más vendido

-- Factura 1005 (Enero 2024: No debe salir en las de 2023)
(3, 1005, 1200.00, 6),   -- Leche (Lácteos)
(6, 1005, 1100.00, 2);   -- Fideos (Secos)


-- CONSULTAS
-- 3. Nombre de los productos vendidos en mayo de 2023

-- 4.  Facturas (número y fecha) que incluyeron productos del rubro “Lácteos”

-- 5.  Productos junto con la cantidad total vendida en 2023

-- 6. Nombre del producto más vendido (en cantidad total)

-- 7. Facturas que hayan incluido solamente productos del rubro “Bebidas”

-- ACTUALIZACIÓN DE DATOS

-- 8. Insertar un nuevo producto: “Arroz Fino”, rubro “Secos”, precio 1580.50

-- 9. Actualizar el precio actual del producto “Yogurt La Serenísima” a 3550

-- 10. Eliminar el producto “Gaseosa Cola 2L”

