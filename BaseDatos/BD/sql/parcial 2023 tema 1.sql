create schema parcial1

-- Creación de tablas
CREATE TABLE parcial1.lugar (
    codL INT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    altura INT NOT NULL,
    pais VARCHAR(50) NOT NULL,
    latitud DECIMAL(10,6),
    longitud DECIMAL(10,6)
);

CREATE TABLE parcial1.competidor (
    cuil INT PRIMARY KEY,
    nya VARCHAR(100) NOT NULL,
    sexo CHAR(1) CHECK (sexo IN ('M', 'F')),
    telc VARCHAR(20),
    twitter VARCHAR(50),
    cantseg INT DEFAULT 0
);

CREATE TABLE parcial1.competencia (
    num INT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    fechaI DATE NOT NULL,
    dificultad INT CHECK (dificultad BETWEEN 1 AND 6),
    codL INT REFERENCES parcial1.lugar(codL)
);

CREATE TABLE parcial1.participa (
    cuil INT REFERENCES parcial1.competidor(cuil),
    num INT REFERENCES parcial1.competencia(num),
    cumbre CHAR(2) CHECK (cumbre IN ('SI', 'NO')),
    PRIMARY KEY (cuil, num)
);

-- Lugares famosos
INSERT INTO parcial1.lugar VALUES 
(2600, 'Monte Everest', 8848, 'Nepal', 27.9881, 86.9250),
(1001, 'Alpes Suizos', 4810, 'Suiza', 46.5588, 8.0226),
(1002, 'Aconcagua', 6961, 'Argentina', -32.6532, -70.0106),
(1003, 'Himalaya', 8848, 'Nepal', 27.9881, 86.9250),
(1004, 'Mont Blanc', 4808, 'Francia', 45.8326, 6.8656);

-- Competidores
INSERT INTO parcial1.competidor VALUES
(1, 'Alex Honnold', 'M', '+123456789', '@alexhonnold', 500000),
(2, 'Lynn Hill', 'F', '+987654321', '@lynnhill', 250000),
(3, 'Reinhold Messner', 'M', '+112233445', '@rmessner', 750000),
(4, 'Ueli Steck', 'M', '+556677889', '@uelisteck', 300000),
(5, 'Gerlinde Kaltenbrunner', 'F', '+998877665', '@gkaltenbrunner', 200000);

-- Competencias
INSERT INTO parcial1.competencia VALUES
(101, 'Campeonato Alpino 2023', '2023-07-15', 4, 1001),
(102, 'Desafío Himalaya', '2021-05-20', 6, 1003),
(103, 'Copa Aconcagua', '2022-11-10', 5, 1002),
(104, 'Reto Mont Blanc', '2021-09-05', 3, 1004),
(105, 'Extremo Everest', '2023-10-12', 6, 2600);

-- Participaciones
INSERT INTO parcial1.participa VALUES
(1, 101, 'SI'), (1, 102, 'SI'), (1, 103, 'NO'),
(2, 101, 'NO'), (2, 104, 'SI'), (3, 102, 'SI'), 
(3, 103, 'SI'), (3, 105, 'SI'), (4, 101, 'SI'),
(4, 102, 'NO'), (4, 104, 'SI'), (5, 103, 'NO'), 
(5, 105, 'NO');


--consultas
--1) Competencias (nombre) en lugar 2600 con cantidad de participantes
select compete.nombre, count(*) as cant
from parcial1.competencia compete
join parcial1.participa par on compete.num=par.num
where compete.codL=2600
group by compete.num;

insert into parcial1.competencia values 
(106, 'xddd', '2025-10-12', 3, 2600);
insert into parcial1.participa values 
(1, 106, 'SI'), (4, 106, 'SI'), (3, 106, 'SI');

--2) Competencias (nombre y dificultad) en Los Alpes en 2023
select compete.nombre, compete.dificultad
from parcial1.competencia compete
join parcial1.lugar lu on compete.codL=lu.codL
where lower(lu.nombre) like '%alpes%' and extract(year from compete.fechaI)=2023;

--3) Competencias (todos los datos) con solo participantes hombres
select compete.*
from parcial1.competencia compete
where not exists (
	select *
	from parcial1.participa par
	join parcial1.competidor competi on par.cuil=competi.cuil
	where par.num=compete.num and competi.sexo='F');

--4) Competidores (todos los datos) que escalaron Himalaya pero no Aconcagua
select competi.*
from parcial1.competidor competi
where exists (
	select *
	from parcial1.participa par
	join parcial1.competencia compete on par.num=compete.num
	join parcial1.lugar lu on compete.codL=lu.codL
	where competi.cuil=par.cuil and lower(lu.nombre) like '%himalaya%')
and not exists (
	select *
	from parcial1.participa par
	join parcial1.competencia compete on par.num=compete.num
	join parcial1.lugar lu on compete.codL=lu.codL
	where competi.cuil=par.cuil and lower(lu.nombre) like '%aconcagua%');

--5) Competencias (todos los datos) con al menos 5 hombres en cumbre
select compete.*
from parcial1.competencia compete
join parcial1.participa par on compete.num=par.num
join parcial1.competidor competi on par.cuil=competi.cuil
where par.cumbre='SI' and competi.sexo='M'
group by compete.num
having count(*)>=5;

insert into parcial1.competidor values 
(6, 'alejo', 'M', '+24234234', '@alejo', 30),
(7, 'kbto', 'M', '+24364334', '@kbto', 200);
insert into parcial1.participa values 
(6, 106, 'SI'), (7, 106, 'SI');

--6) Cantidad de lugares con competencias dificultad 3
select count(distinct codL) as cant
from parcial1.competencia 
where dificultad=3;

--7) Twitter de competidores en todas las competencias 2021
select competi.twitter
from parcial1.competidor competi
where not exists (
	select *
	from parcial1.competencia compete
	where extract(year from compete.fechaI)=2021 and not exists(
		select *
		from parcial1.participa par
		where compete.num=par.num and par.cuil=competi.cuil));
