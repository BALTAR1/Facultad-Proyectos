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
	codP INT,
	nombreR VARCHAR(30),
	PRIMARY KEY (codP, nombreR),
	FOREIGN KEY (codP) REFERENCES comin.prod(cod),
	FOREIGN KEY (nombreR) REFERENCES comin.rubro(nombre)
);

CREATE TABLE comin.contiene (
	codP INT,
	nroF INT,
	precio REAL,
	cant INT,
	PRIMARY KEY (codP, nroF),
	FOREIGN KEY (codP) REFERENCES comin.prod(cod),
	FOREIGN KEY (nroF) REFERENCES comin.fac(nro)
);

INSERT INTO comin.prod VALUES
(1, 'Leche Entera', 950.75),
(2, 'Queso Cremoso', 2500.00),
(3, 'Yogurt Frutilla', 1350.50),
(4, 'Manteca 200g', 1200.00),
(5, 'Crema de Leche', 1100.25);

INSERT INTO comin.rubro VALUES
('Lácteos', 'Refrigerado'),
('Frescos', 'Refrigerado'),
('Secos', 'Ambiente'),
('Congelados', 'Frío'),
('Panificados', 'Ambiente');

INSERT INTO comin.pertenece VALUES
(1, 'Lácteos'),         -- Leche Entera
(2, 'Lácteos'),         -- Queso Cremoso
(3, 'Lácteos'),         -- Yogurt La Serenisima
(3, 'Frescos'),         -- Yogurt La Serenisima también en frescos
(4, 'Frescos'),         -- Manteca
(5, 'Lácteos');         -- Crema de Leche

INSERT INTO comin.fac VALUES
(1001, '20-12345678-3', '2023-05-15'),
(1002, '27-98765432-1', '2023-05-20'),
(1003, '23-45678901-9', '2023-06-01');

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
--EJ 2 
--3)
SELECT nombre FROM comin.prod WHERE cod in 
(SELECT CODP FROM 
(comin.contiene JOIN (SELECT nro FROM comin.fac WHERE extract(year from fecha)=2023 and extract(month from fecha)=05) ON nrof=nro));
--4)
SELECT nro, fecha FROM comin.fac WHERE nro in 
(
	SELECT nrof FROM 
		(comin.contiene NATURAL JOIN
			(comin.prod JOIN comin.pertenece ON codp=cod)
		)
);
--5)
SELECT nombre,SUM(cant) FROM 
	(comin.prod JOIN 
		(comin.contiene JOIN 
			(SELECT nro FROM comin.fac WHERE 
					extract(year from fecha)=2023 and extract(month from fecha)=05) ON nrof=nro) ON cod=codp) group by nombre;
--6)
SELECT nombre,sum(cant) AS c FROM 
	(comin.prod JOIN 
		(comin.contiene JOIN 
			(SELECT nro FROM comin.fac) ON nrof=nro) ON cod=codp) 
				group by nombre 
					ORDER BY c desc limit 1;
