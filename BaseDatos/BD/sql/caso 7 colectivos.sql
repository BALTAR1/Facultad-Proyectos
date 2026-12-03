-- Script PostgreSQL para Empresas de Colectivos

-- Eliminación de tablas si existen
DROP TABLE IF EXISTS reco CASCADE;
DROP TABLE IF EXISTS calles CASCADE;
DROP TABLE IF EXISTS uni CASCADE;
DROP TABLE IF EXISTS marcas CASCADE;
DROP TABLE IF EXISTS lin CASCADE;
DROP TABLE IF EXISTS chof CASCADE;
DROP TABLE IF EXISTS emp CASCADE;

-- Creación de tablas
CREATE TABLE emp (
    cuit VARCHAR(13) PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    dir VARCHAR(100) NOT NULL,
    tel VARCHAR(20) NOT NULL
);

CREATE TABLE marcas (
    codM INTEGER PRIMARY KEY,
    nom VARCHAR(50) NOT NULL
);

CREATE TABLE lin (
    codL INTEGER PRIMARY KEY,
    descr VARCHAR(100) NOT NULL,
    cuit VARCHAR(13) NOT NULL,
    FOREIGN KEY (cuit) REFERENCES emp(cuit)
);

CREATE TABLE uni (
    patente VARCHAR(10) PRIMARY KEY,
    modelo INTEGER NOT NULL,
    codM INTEGER NOT NULL,
    codL INTEGER NOT NULL,
    FOREIGN KEY (codM) REFERENCES marcas(codM),
    FOREIGN KEY (codL) REFERENCES lin(codL)
);

CREATE TABLE chof (
    cuil VARCHAR(13) PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    edad INTEGER NOT NULL CHECK (edad >= 18),
    dom VARCHAR(100) NOT NULL,
    celular VARCHAR(20) NOT NULL,
    patente VARCHAR(10) NOT NULL,
    turno CHAR(1) NOT NULL CHECK (turno IN ('M', 'T', 'N')),
    FOREIGN KEY (patente) REFERENCES uni(patente)
);

CREATE TABLE calles (
    codC INTEGER PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    orient VARCHAR(2) NOT NULL CHECK (orient IN ('N', 'S', 'E', 'O', 'NE', 'NO', 'SE', 'SO'))
);

CREATE TABLE reco (
    codL INTEGER,
    codC INTEGER,
    orden INTEGER NOT NULL,
    cantCuad INTEGER NOT NULL CHECK (cantCuad > 0),
    PRIMARY KEY (codL, codC, orden),
    FOREIGN KEY (codL) REFERENCES lin(codL),
    FOREIGN KEY (codC) REFERENCES calles(codC)
);

-- Inserción de datos de prueba

-- Empresas de ómnibus
INSERT INTO emp VALUES 
('30-12345678-9', 'La Positiva', 'Av. Libertador 1234', '264-4123456'),
('30-87654321-0', 'El Rápido', 'Calle San Martín 567', '264-4654321'),
('30-56789012-3', 'Nuevo Expreso', 'Av. Córdoba 890', '264-4789012'),
('30-10987654-3', 'TransCity', 'Calle Las Heras 432', '264-4345678'),
('30-24681012-1', 'Urbano', 'Av. Rawson 765', '264-4567890');

-- Marcas de colectivos
INSERT INTO marcas VALUES 
(1, 'Mercedes Benz'),
(2, 'Scania'),
(3, 'Volkswagen'),
(4, 'Iveco'),
(5, 'Volvo');

-- Líneas de colectivos
INSERT INTO lin VALUES 
(101, 'Línea A - Centro-Hospital', '30-12345678-9'),
(102, 'Línea B - Sur-Norte', '30-12345678-9'),
(103, 'Línea C - Este-Oeste', '30-87654321-0'),
(104, 'Línea D - Circunvalación', '30-87654321-0'),
(105, 'Línea E - Universidad-Terminal', '30-56789012-3'),
(106, 'Línea F - Centro-Aeropuerto', '30-56789012-3'),
(107, 'Línea G - Villa Krause-Capital', '30-10987654-3'),
(108, 'Línea H - Centro-Caucete', '30-10987654-3'),
(109, 'Línea I - Pocito-Capital', '30-24681012-1'),
(110, 'Línea J - Circular Centro', '30-24681012-1');

-- Unidades (colectivos)
INSERT INTO uni VALUES 
('AB123CD', 2009, 1, 101),  -- Mercedes Benz - La Positiva - Línea A
('BC234DE', 2010, 1, 102),  -- Mercedes Benz - La Positiva - Línea B
('CD345EF', 2009, 2, 103),  -- Scania - El Rápido - Línea C
('DE456FG', 2011, 2, 104),  -- Scania - El Rápido - Línea D
('EF567GH', 2010, 3, 105),  -- Volkswagen - Nuevo Expreso - Línea E
('FG678HI', 2012, 3, 106),  -- Volkswagen - Nuevo Expreso - Línea F
('GH789IJ', 2011, 4, 107),  -- Iveco - TransCity - Línea G
('HI890JK', 2013, 4, 108),  -- Iveco - TransCity - Línea H
('IJ901KL', 2012, 5, 109),  -- Volvo - Urbano - Línea I
('JK012LM', 2014, 5, 110),  -- Volvo - Urbano - Línea J
('KL123MN', 2009, 1, 101),  -- Mercedes Benz - La Positiva - Línea A
('LM234NO', 2009, 1, 102),  -- Mercedes Benz - La Positiva - Línea B
('MN345OP', 2010, 2, 103),  -- Scania - El Rápido - Línea C
('NO456PQ', 2011, 3, 104),  -- Volkswagen - El Rápido - Línea D
('OP567QR', 2012, 4, 105),  -- Iveco - Nuevo Expreso - Línea E
('PQ678RS', 2013, 5, 106),  -- Volvo - Nuevo Expreso - Línea F
('QR789ST', 2014, 1, 107),  -- Mercedes Benz - TransCity - Línea G
('RS890TU', 2015, 2, 108),  -- Scania - TransCity - Línea H
('ST901UV', 2016, 3, 109),  -- Volkswagen - Urbano - Línea I
('TU012VW', 2017, 4, 110),  -- Iveco - Urbano - Línea J
('UV123WX', 2018, 5, 101),  -- Volvo - La Positiva - Línea A
('VW234XY', 2019, 1, 102),  -- Mercedes Benz - La Positiva - Línea B
('WX345YZ', 2020, 2, 103),  -- Scania - El Rápido - Línea C
('XY456ZA', 2021, 3, 104),  -- Volkswagen - El Rápido - Línea D
('YZ567AB', 2022, 4, 105);  -- Iveco - Nuevo Expreso - Línea E

-- Choferes
INSERT INTO chof VALUES 
('20-12345678-9', 'Juan Pérez', 35, 'Calle A 123', '264-154123456', 'AB123CD', 'M'),
('20-23456789-0', 'María González', 42, 'Calle B 234', '264-154234567', 'BC234DE', 'T'),
('20-34567890-1', 'Carlos López', 38, 'Calle C 345', '264-154345678', 'CD345EF', 'N'),
('20-45678901-2', 'Ana Martínez', 29, 'Calle D 456', '264-154456789', 'DE456FG', 'M'),
('20-56789012-3', 'Roberto Sánchez', 45, 'Calle E 567', '264-154567890', 'EF567GH', 'T'),
('20-67890123-4', 'Laura García', 33, 'Calle F 678', '264-154678901', 'FG678HI', 'N'),
('20-78901234-5', 'Pedro Fernández', 40, 'Calle G 789', '264-154789012', 'GH789IJ', 'M'),
('20-89012345-6', 'Lucía Rodríguez', 37, 'Calle H 890', '264-154890123', 'HI890JK', 'T'),
('20-90123456-7', 'Miguel Torres', 44, 'Calle I 901', '264-154901234', 'IJ901KL', 'N'),
('20-01234567-8', 'Sofía Ruiz', 31, 'Calle J 012', '264-154012345', 'JK012LM', 'M'),
('20-11223344-5', 'Diego Gómez', 39, 'Calle K 123', '264-154112233', 'KL123MN', 'T'),
('20-22334455-6', 'Valeria Castro', 36, 'Calle L 234', '264-154223344', 'LM234NO', 'N'),
('20-33445566-7', 'Federico Díaz', 41, 'Calle M 345', '264-154334455', 'MN345OP', 'M'),
('20-44556677-8', 'Daniela Vargas', 30, 'Calle N 456', '264-154445566', 'NO456PQ', 'T'),
('20-55667788-9', 'Martín Flores', 34, 'Calle O 567', '264-154556677', 'OP567QR', 'N'),
('20-66778899-0', 'Natalia Acosta', 43, 'Calle P 678', '264-154667788', 'PQ678RS', 'M'),
('20-77889900-1', 'Adrián Peralta', 32, 'Calle Q 789', '264-154778899', 'QR789ST', 'T'),
('20-88990011-2', 'Carolina Vega', 38, 'Calle R 890', '264-154889900', 'RS890TU', 'N'),
('20-99001122-3', 'Gustavo Mendoza', 45, 'Calle S 901', '264-154990011', 'ST901UV', 'M'),
('20-00112233-4', 'Mariana Ríos', 37, 'Calle T 012', '264-155001122', 'TU012VW', 'T'),
('20-11223344-9', 'Sebastián Luna', 33, 'Calle U 123', '264-155112233', 'UV123WX', 'N'),
('20-22334455-0', 'Florencia Paz', 40, 'Calle V 234', '264-155223344', 'VW234XY', 'M'),
('20-33445566-1', 'Julián Sosa', 36, 'Calle W 345', '264-155334455', 'WX345YZ', 'T'),
('20-44556677-2', 'Cecilia Medina', 29, 'Calle X 456', '264-155445566', 'XY456ZA', 'N'),
('20-55667788-3', 'Héctor Campos', 42, 'Calle Y 567', '264-155556677', 'YZ567AB', 'M');

-- Calles
INSERT INTO calles VALUES 
(1, 'Av. Libertador', 'E'),
(2, 'San Martín', 'N'),
(3, 'Mitre', 'N'),
(4, 'Córdoba', 'E'),
(5, 'Las Heras', 'S'),
(6, 'Sarmiento', 'O'),
(7, 'Rawson', 'S'),
(8, 'Entre Ríos', 'E'),
(9, 'Mendoza', 'O'),
(10, '9 de Julio', 'N'),
(11, 'Rivadavia', 'E'),
(12, 'Laprida', 'S'),
(13, 'Belgrano', 'O'),
(14, 'España', 'N'),
(15, 'Chile', 'S'),
(16, 'Uruguay', 'E'),
(17, 'Brasil', 'O'),
(18, 'Jujuy', 'N'),
(19, 'Tucumán', 'S'),
(20, 'Santa Fe', 'E');

-- Recorridos de líneas
-- Línea A - Centro-Hospital
INSERT INTO reco VALUES 
(101, 1, 1, 4),  -- Av. Libertador
(101, 2, 2, 3),  -- San Martín
(101, 3, 3, 5),  -- Mitre
(101, 4, 4, 2),  -- Córdoba
(101, 7, 5, 6);  -- Rawson

-- Línea B - Sur-Norte
INSERT INTO reco VALUES 
(102, 5, 1, 4),  -- Las Heras
(102, 6, 2, 3),  -- Sarmiento
(102, 7, 3, 5),  -- Rawson
(102, 8, 4, 6),  -- Entre Ríos
(102, 2, 5, 2),  -- San Martín
(102, 9, 6, 3),  -- Mendoza
(102, 3, 7, 4);  -- Mitre

-- Línea C - Este-Oeste
INSERT INTO reco VALUES 
(103, 10, 1, 3),  -- 9 de Julio
(103, 11, 2, 5),  -- Rivadavia
(103, 2, 3, 4),   -- San Martín
(103, 12, 4, 2),  -- Laprida
(103, 13, 5, 3),  -- Belgrano
(103, 14, 6, 6),  -- España
(103, 3, 7, 2);   -- Mitre

-- Línea D - Circunvalación
INSERT INTO reco VALUES 
(104, 1, 1, 4),  -- Av. Libertador
(104, 11, 2, 5), -- Rivadavia
(104, 15, 3, 6), -- Chile
(104, 16, 4, 4), -- Uruguay
(104, 5, 5, 3),  -- Las Heras
(104, 2, 6, 5),  -- San Martín
(104, 17, 7, 4), -- Brasil
(104, 18, 8, 2), -- Jujuy
(104, 3, 9, 1),  -- Mitre
(104, 3, 10, 2); -- Mitre (pasa dos veces)

-- Línea E - Universidad-Terminal
INSERT INTO reco VALUES 
(105, 19, 1, 3), -- Tucumán
(105, 20, 2, 5), -- Santa Fe
(105, 4, 3, 4),  -- Córdoba
(105, 2, 4, 3),  -- San Martín
(105, 6, 5, 2),  -- Sarmiento
(105, 7, 6, 6),  -- Rawson
(105, 8, 7, 4);  -- Entre Ríos

-- Línea F - Centro-Aeropuerto
INSERT INTO reco VALUES 
(106, 10, 1, 5), -- 9 de Julio
(106, 2, 2, 3),  -- San Martín
(106, 11, 3, 4), -- Rivadavia
(106, 12, 4, 6), -- Laprida
(106, 13, 5, 2), -- Belgrano
(106, 14, 6, 3); -- España

-- Línea G - Villa Krause-Capital
INSERT INTO reco VALUES 
(107, 15, 1, 4), -- Chile
(107, 3, 2, 5),  -- Mitre
(107, 16, 3, 3), -- Uruguay
(107, 17, 4, 2), -- Brasil
(107, 18, 5, 4), -- Jujuy
(107, 19, 6, 3); -- Tucumán

-- Línea H - Centro-Caucete
INSERT INTO reco VALUES 
(108, 1, 1, 5),  -- Av. Libertador
(108, 20, 2, 6), -- Santa Fe
(108, 3, 3, 4),  -- Mitre
(108, 4, 4, 3),  -- Córdoba
(108, 5, 5, 7),  -- Las Heras
(108, 6, 6, 5),  -- Sarmiento
(108, 7, 7, 3),  -- Rawson
(108, 8, 8, 4),  -- Entre Ríos
(108, 9, 9, 2),  -- Mendoza
(108, 10, 10, 6); -- 9 de Julio

-- Línea I - Pocito-Capital
INSERT INTO reco VALUES 
(109, 11, 1, 3), -- Rivadavia
(109, 12, 2, 4), -- Laprida
(109, 13, 3, 5), -- Belgrano
(109, 14, 4, 2), -- España
(109, 15, 5, 3), -- Chile
(109, 16, 6, 6); -- Uruguay

-- Línea J - Circular Centro
INSERT INTO reco VALUES 
(110, 2, 1, 4),   -- San Martín
(110, 3, 2, 3),   -- Mitre
(110, 4, 3, 2),   -- Córdoba
(110, 5, 4, 5),   -- Las Heras
(110, 2, 5, 3),   -- San Martín (pasa dos veces)
(110, 9, 6, 4),   -- Mendoza
(110, 10, 7, 2);  -- 9 de Julio