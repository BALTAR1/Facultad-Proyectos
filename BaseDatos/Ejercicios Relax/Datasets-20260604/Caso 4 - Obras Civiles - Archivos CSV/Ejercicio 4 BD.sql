CREATE SCHEMA ejercicio4;
SET search_path TO ejercicio4;
-- Se consideran las siguientes relaciones:
/*
obras = {co, desc, direc, zona, empCon}
materiales = {cm, desc, precio}
ferreterías = {cuit, nom, direc, zona, tel}
pedidos = {co, cm, cuit, fecha, cant} 
*/
CREATE TABLE obras (
    co INTEGER PRIMARY KEY,
    des VARCHAR(50) NOT NULL,
    direc VARCHAR(50) NOT NULL,
	zona VARCHAR(50) NOT NULL,
	empCon VARCHAR(50) NOT NULL
);

CREATE TABLE materiales (
    cm INTEGER PRIMARY KEY,
    des VARCHAR(30) NOT NULL,
	precio FLOAT NOT NULL
);

CREATE TABLE ferreterias (
    cuit BIGINT PRIMARY KEY,
    nom VARCHAR(30) NOT NULL,
	direc VARCHAR(30) NOT NULL,
	zona VARCHAR(30) NOT NULL,
    tel VARCHAR(30) NOT NULL
);

CREATE TABLE pedidos (
    co INTEGER,
    cm INTEGER,
    cuit BIGINT,
    fecha DATE NOT NULL,
    cant INTEGER NOT NULL,
    
    -- Definición de la Clave Primaria compuesta
    PRIMARY KEY (co, cm, cuit, fecha),
    
    -- Definición de las Claves Foráneas a nivel de tabla
    FOREIGN KEY (co) REFERENCES obras(co),
    FOREIGN KEY (cm) REFERENCES materiales(cm),
    FOREIGN KEY (cuit) REFERENCES ferreterias(cuit)
);

-- Carga de datos desde los CSV (Copie los archivos en la raíz)
COPY obras (co, des, direc, zona, empCon)
FROM 'C:\\obras.csv'
WITH (FORMAT csv, HEADER true);

COPY materiales (cm, des, precio)
FROM 'C:\\materiales.csv'
WITH (FORMAT csv, HEADER true);

COPY ferreterias (cuit, nom, direc, zona, tel)
FROM 'C:\\ferreterias.csv'
WITH (FORMAT csv, HEADER true);

COPY pedidos (co, cm, cuit, fecha, cant)
FROM 'C:\\pedidos.csv'
WITH (FORMAT csv, HEADER true);

SELECT * FROM obras;
SELECT * FROM ferreterias;
SELECT * FROM materiales;
SELECT * FROM pedidos;

-- CONSULTAS
-- 1. Materiales (descripción) pedidos el día 06/06/2020.

SELECT m.des AS descripcion_material
FROM ejercicio4.materiales m 
JOIN ejercicio4.pedidos p ON m.cm = p.cm
WHERE p.fecha = '2020-06-06';

-- 2. Para cada obra (indicando descripción de la misma) todos los materiales solicitados (descripción).

SELECT o.des, m.des
FROM ejercicio4.obras o
JOIN ejercicio4.pedidos p ON o.co = p.co
JOIN ejercicio4.materiales m ON p.cm = m.cm;

-- 3. Idem anterior, pero deben informarse todas las obras, más allá que aún no tenga materiales pedidos.
/* PARA COMENTAR */
SELECT o.des, m.des
FROM ejercicio4.obras o
LEFT JOIN ejercicio4.pedidos p ON o.co = p.co
LEFT JOIN ejercicio4.materiales m ON p.cm = m.cm;

-- 4. Cantidad total de bolsas de cal que han sido pedidas a la ferretería MR S.A.

SELECT SUM(p.cant) AS total_bolsas_cal
FROM ejercicio4.pedidos p
JOIN ejercicio4.materiales m ON p.cm = m.cm
JOIN ejercicio4.ferreterias f ON p.cuit = f.cuit 
WHERE LOWER(m.des) = 'bolsas de cal' AND LOWER(f.nom) LIKE '%mr s.a.%';/* WHERE LOWER(m.des) = 'bolsas de cal': Pasa toda la descripción a minúsculas antes de comparar */

-- 5. Cantidad total de obras que han pedido materiales a la ferretería MR S.A.

/*La palabra mágica DISTINCT agarra esa lista de códigos (10, 10, 10, 25, 25), borra los duplicados en la memoria, se queda solo con (10, 25) y recién ahí los cuenta*/
SELECT COUNT(DISTINCT p.co) AS cantidad_obras
FROM ejercicio4.pedidos p
JOIN ejercicio4.ferreterias f ON p.cuit = f.cuit
WHERE LOWER(f.nom) LIKE '%mr s.a.%';

-- 6. Para cada material pedido a alguna ferretería, el código de material, código de obra y la cantidad total pedida (independientemente de la ferretería).

SELECT p.cm, p.co, SUM(p.cant) AS cantidad_total
FROM ejercicio4.pedidos p
GROUP BY p.cm, p.co;

-- 7. Descripción de materiales pedidos para alguna obra en una cantidad promedio mayor a 320 unidades.

SELECT m.des AS material
FROM ejercicio4.materiales m
JOIN ejercicio4.pedidos p ON m.cm = p.cm
GROUP BY m.des, p.co
HAVING AVG(p.cant) > 320;

-- 8. Nombre del material menos pedido (en cantidad total).

SELECT m.des, SUM(p.cant) AS total_pedido
FROM ejercicio4.materiales m
JOIN ejercicio4.pedidos p ON m.cm = p.cm
GROUP BY m.des
ORDER BY total_pedido ASC
LIMIT 1;

-- 9. Descripción de las obras que no han utilizado pintura.

SELECT o.des
FROM ejercicio4.obras o
WHERE o.co NOT IN (
    SELECT p.co 
    FROM ejercicio4.pedidos p
    JOIN ejercicio4.materiales m ON p.cm = m.cm
    WHERE LOWER(m.des) LIKE '%pintura%');
	
-- 10. Nombre de las obras abastecidas totalmente por la ferretería MR S.A.

SELECT o.des
FROM ejercicio4.obras o
WHERE o.co NOT IN (
    SELECT p.co 
    FROM ejercicio4.pedidos p
    JOIN ejercicio4.ferreterias f ON p.cuit = f.cuit
    WHERE LOWER(f.nom) NOT LIKE '%mr s.a.%');
	
-- 11. Nombre de los materiales que han sido pedidos para todas las obras realizadas.

SELECT m.des
FROM ejercicio4.materiales m
JOIN ejercicio4.pedidos p ON m.cm = p.cm
GROUP BY m.des
HAVING COUNT(DISTINCT p.co) = (SELECT COUNT(*) FROM ejercicio4.obras);

-- ACTUALIZACIÓN DE DATOS
-- 12. Cambie el número de teléfono de la Ferretería San Ignacio almacenado por el número 4312548.

UPDATE ejercicio4.ferreterias
SET tel = 4312548
WHERE LOWER(nom) LIKE '%san ignacio%';

-- 13. Elimine el material con descripción Cemento Avellaneda.

DELETE FROM ejercicio4.materiales
WHERE LOWER(des) LIKE '%cemento avellaneda%';

-- TABLAS VIRTUALES/VISTAS de SQL ESTO EN TEORIA NO SE EVALUA
-- 14. Especifique la Vista “obrasCuyoNorte” que contenga cO (código de la obra), direc(dirección de la obra) y empCon (empresa constructora) de las obras ubicadas en la zona Santa Lucia.

CREATE VIEW obrasCuyoNorte AS
SELECT co, direc, empcon
FROM ejercicio4.obras
WHERE LOWER(zona) LIKE '%santa lucia%';

-- 15. Especifique la Vista “obrasMat” que contenga obra (código de la obra), empresa (empresa constructora), material (descripción del material) y cantMat (cantidad de materiales pedidos).

CREATE VIEW obrasMat AS
SELECT p.co AS obra, o.empcon AS empresa, m.des AS material, p.cant AS cantmat
FROM ejercicio4.pedidos p
JOIN ejercicio4.obras o ON p.co = o.co
JOIN ejercicio4.materiales m ON p.cm = m.cm;

-- a. Muestre los datos contenidos en la vista, ordenados según obra (descendente) y material (ascendente).

SELECT * FROM obrasMat
ORDER BY obra DESC, material ASC;

-- b. Muestre, a través de la vista, la cantidad de materiales pedidos de las obras incrementándolas en 100.

SELECT obra, empresa, material, cantmat + 100 AS cantidad_incrementada
FROM obrasMat;

-- GESTIÓN DE USUARIOS ESTO EN TEORIA TAMPOCO SE EVALUA 
 -- 16. Cree los siguientes usuarios y otorgueles los privilegios indicados:
-- ● adminUser: Este usuario debe tener permisos completos (SELECT, INSERT, UPDATE, ALTER) sobre todas las tablas del esquema de Obras Civiles.
GRANT SELECT, INSERT, UPDATE, ALTER 
ON ALL TABLES IN SCHEMA ejercicio4 
TO adm
-- ● consultorUser: Este usuario solo debe tener permisos de SELECT sobre todas las tablas del esquema.inUser;
GRANT SELECT 
ON ALL TABLES IN SCHEMA ejercicio4 
TO consultorUser;
