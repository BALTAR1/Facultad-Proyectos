-- Comercio Minorista
-- CREACIÓN Y CARGA DE DATOS
CREATE SCHEMA comin

CREATE TABLE comin.prod (
	cod INT PRIMARY KEY,
	nombre VARCHAR(30),
	precioA REAL
);

CREATE TABLE comin.fac (
	nro INT PRIMARY KEY,
	cuilCliente VARCHAR(15),
	fecha DATE	
);

CREATE TABLE comin.rubro (
	nombre VARCHAR(30) PRIMARY KEY,
	condAlm VARCHAR(20)
);

CREATE TABLE comin.pertenece (
	cod INT,
	nombre VARCHAR(30),
	PRIMARY KEY (cod, nombre),
	FOREIGN KEY (cod) REFERENCES comin.prod(cod),
	FOREIGN KEY (nombre) REFERENCES comin.rubro(nombre)
);

CREATE TABLE comin.contiene (
	cod INT,
	nro INT,
	precio REAL,
	cant INT,
	PRIMARY KEY (cod, nro),
	FOREIGN KEY (cod) REFERENCES comin.prod(cod),
	FOREIGN KEY (nro) REFERENCES comin.fac(nro)
);

--Consigna 2
INSERT INTO comin.prod VALUES
(1, 'Leche Entera', 950.75),
(2, 'Queso Cremoso', 2500.00),
(3, 'Yogurt Frutilla', 1350.50),
(4, 'Manteca 200g', 1200.00),
(5, 'Crema de Leche', 1100.25);

INSERT INTO comin.rubro VALUES
('Lacteos', 'Refrigerado'),
('Frescos', 'Refrigerado'),
('Secos', 'Ambiente'),
('Congelados', 'Frio'),
('Panificados', 'Ambiente');

INSERT INTO comin.pertenece VALUES
(1, 'Lacteos'),         -- Leche Entera
(2, 'Lacteos'),         -- Queso Cremoso
(3, 'Lacteos'),         -- Yogurt La Serenisima
(3, 'Frescos'),         -- Yogurt La Serenisima también en frescos
(4, 'Frescos'),         -- Manteca
(5, 'Lacteos');         -- Crema de Leche

INSERT INTO comin.fac VALUES
(1001, '20-12345678-3', '2023-05-15'),
(1002, '27-98765432-1', '2023-05-20'),
(1003, '23-45678901-9', '2024-06-01');

INSERT INTO comin.contiene VALUES
(1, 1001, 950.75, 2),     -- Leche en factura 1001
(2, 1001, 2500.00, 1),    -- Queso en factura 1001
(3, 1002, 1350.50, 3),    -- Yogurt en factura 1002
(4, 1002, 1200.00, 1),    -- Manteca en factura 1002
(5, 1003, 1100.25, 2);    -- Crema en factura 1003

SELECT * FROM comin.prod
SELECT * FROM comin.fac
SELECT * FROM comin.rubro
SELECT * FROM comin.pertenece
SELECT * FROM comin.contiene

--Consigna 3

SELECT nombre FROM comin.prod WHERE cod in (
	SELECT cod FROM comin.contiene WHERE nro in (
		SELECT nro FROM comin.fac WHERE fecha >= '2022-05-01' and fecha <= '2023-09-31'
	)
)

--Consigna 4

SELECT nro, fecha FROM comin.fac WHERE nro in(
	SELECT nro FROM comin.contiene WHERE cod in(
		SELECT cod FROM comin.pertenece WHERE nombre in(
			SELECT nombre FROM comin.rubro WHERE nombre = 'Lacteos'
		)
	)
)

--Consigna 5

SELECT nombre, SUM(cant)
FROM comin.prod
NATURAL JOIN comin.contiene
NATURAL JOIN comin.fac
WHERE EXTRACT(YEAR FROM fecha) = 2023
GROUP BY nombre;

--Consigna 6

SELECT nombre, SUM(cant)
FROM comin.prod
NATURAL JOIN comin.contiene
GROUP BY nombre
ORDER BY sum desc
LIMIT 1;

--Consigna 7

SELECT DISTINCT nro FROM comin.fac NATURAL JOIN
comin.contiene NATURAL JOIN 
comin.pertenece NATURAL JOIN
comin.rubro WHERE condAlm = 'Refrigerado';

UPDATE comin.fac SET fecha = '2024-06-01' WHERE nro = 1003