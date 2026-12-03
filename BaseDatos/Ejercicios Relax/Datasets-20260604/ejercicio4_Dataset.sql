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

-- 2. Para cada obra (indicando descripción de la misma) todos los materiales solicitados (descripción).

-- 3. Idem anterior, pero deben informarse todas las obras, más allá que aún no tenga materiales pedidos.

-- 4. Cantidad total de bolsas de cal que han sido pedidas a la ferretería MR S.A.

-- 5. Cantidad total de obras que han pedido materiales a la ferretería MR S.A.

-- 6. Para cada material pedido a alguna ferretería, el código de material, código de obra y la cantidad total pedida (independientemente de la ferretería).

-- 7. Descripción de materiales pedidos para alguna obra en una cantidad promedio mayor a 320 unidades.

-- 8. Nombre del material menos pedido (en cantidad total).

-- 9. Descripción de las obras que no han utilizado pintura.

-- 10. Nombre de las obras abastecidas totalmente por la ferretería MR S.A.

-- 11. Nombre de los materiales que han sido pedidos para todas las obras realizadas.

-- ACTUALIZACIÓN DE DATOS
-- 12. Cambie el número de teléfono de la Ferretería San Ignacio almacenado por el número 4312548.

-- 13. Elimine el material con descripción Cemento Avellaneda.

-- TABLAS VIRTUALES/VISTAS de SQL
-- 14. Especifique la Vista “obrasCuyoNorte” que contenga cO (código de la obra), direc(dirección de la obra) y empCon (empresa constructora) de las obras ubicadas en la zona Santa Lucia.

-- 15. Especifique la Vista “obrasMat” que contenga obra (código de la obra), empresa (empresa constructora), material (descripción del material) y cantMat (cantidad de materiales pedidos).

-- a. Muestre los datos contenidos en la vista, ordenados según obra (descendente) y material (ascendente).

-- b. Muestre, a través de la vista, la cantidad de materiales pedidos de las obras incrementándolas en 100.

-- GESTIÓN DE USUARIOS
 -- 16. Cree los siguientes usuarios y otorgueles los privilegios indicados:
-- ● adminUser: Este usuario debe tener permisos completos (SELECT, INSERT, UPDATE, ALTER) sobre todas las tablas del esquema de Obras Civiles.

-- ● consultorUser: Este usuario solo debe tener permisos de SELECT sobre todas las tablas del esquema. 
