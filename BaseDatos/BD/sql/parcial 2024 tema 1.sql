CREATE SCHEMA parcial2


CREATE TABLE parcial2.programador (
		cuil VARCHAR(50) PRIMARY KEY,
		NyAp VARCHAR(50),
		FNac DATE,
		mail VARCHAR(50),
		paisO VARCHAR(50)
);
CREATE TABLE parcial2.aplicacion (
		codAp INT PRIMARY KEY,
		nomAp VARCHAR(50),
		FCrea DATE,
		lenguaje VARCHAR(50),
		costo FLOAT
);
CREATE TABLE parcial2.desarrolla (
		codAp INT,
		cuil VARCHAR(50),
		FInc DATE,
		CantHoras INT,
		PRIMARY KEY(codAp,cuil)
);

-- Insertar programadores de varios países
INSERT INTO parcial2.programador VALUES
('201', 'Ana Torres', '1990-05-10', 'ana.torres@mail.com', 'Argentina'),
('202', 'Luis Pérez', '1988-03-22', 'luis.perez@mail.com', 'Chile'),
('203', 'María Gómez', '1995-07-15', 'maria.gomez@mail.com', 'Bolivia'),
('204', 'Pedro Silva', '1992-11-30', 'pedro.silva@mail.com', 'Uruguay'),
('205', 'Juan Rojas', '1991-01-05', 'juan.rojas@mail.com', 'Argentina'),
('206', 'Sofía Díaz', '1993-09-18', 'sofia.diaz@mail.com', 'Chile'),
('207', 'Carlos Méndez', '1990-12-12', 'carlos.mendez@mail.com', 'Brasil'),
('208', 'Lucía Vargas', '1996-04-25', 'lucia.vargas@mail.com', 'Bolivia');

-- Insertar aplicaciones con distintos lenguajes y fechas
INSERT INTO parcial2.aplicacion VALUES
(1, 'Sistema Ventas', '2023-01-10', 'Python', 5000),
(2, 'Gestor Escolar', '2022-06-15', 'Java', 7000),
(3, 'App Salud', '2023-03-20', 'Javascript', 6000),
(4, 'Control Stock', '2021-09-05', 'Python', 4000),
(5, 'Red Social', '2023-07-01', 'Javascript', 8000),
(6, 'Finanzas Pro', '2023-11-11', 'Java', 9000);

-- Insertar desarrollos (relaciones entre programadores y aplicaciones)
INSERT INTO parcial2.desarrolla VALUES
(1, '201', '2023-01-15', 120), -- Ana en Sistema Ventas (Python)
(1, '203', '2023-01-20', 100), -- María en Sistema Ventas (Python)
(2, '202', '2022-06-20', 90),  -- Luis en Gestor Escolar (Java)
(2, '205', '2022-07-01', 110), -- Juan en Gestor Escolar (Java)
(3, '201', '2023-03-25', 80),  -- Ana en App Salud (Javascript)
(3, '206', '2023-03-28', 95),  -- Sofía en App Salud (Javascript)
(4, '204', '2021-09-10', 60),  -- Pedro en Control Stock (Python)
(4, '208', '2021-09-12', 70),  -- Lucía en Control Stock (Python)
(5, '202', '2023-07-05', 130), -- Luis en Red Social (Javascript)
(5, '206', '2023-07-10', 120), -- Sofía en Red Social (Javascript)
(6, '205', '2023-11-15', 140), -- Juan en Finanzas Pro (Java)
(6, '207', '2023-11-20', 100); -- Carlos en Finanzas Pro (Java)

-- Casos especiales para cubrir todos los ejercicios:
-- Programador argentino solo en aplicaciones de Argentina
INSERT INTO parcial2.desarrolla VALUES
(1, '205', '2023-01-18', 60); -- Juan en Sistema Ventas (Python)

-- Programador boliviano solo en aplicaciones Python
INSERT INTO parcial2.desarrolla VALUES
(4, '203', '2021-09-15', 50); -- María en Control Stock (Python)

-- Programador argentino y chileno en una misma app
INSERT INTO parcial2.desarrolla VALUES
(3, '202', '2023-03-30', 60); -- Luis en App Salud (Javascript)

-- Programador uruguayo en una sola app
INSERT INTO parcial2.desarrolla VALUES
(2, '204', '2022-06-25', 80); -- Pedro en Gestor Escolar (Java)

--consultas
--TEMA 1
--1)
select pro.*
from parcial2.programador pro
join parcial2.desarrolla des on pro.cuil=des.cuil
join parcial2.aplicacion ap on des.codAp=ap.codAp
where lower(ap.lenguaje) = 'javascript'
intersect
select pro.*
from parcial2.programador pro
join parcial2.desarrolla des on pro.cuil=des.cuil
join parcial2.aplicacion ap on des.codAp=ap.codAp
where lower(ap.lenguaje) = 'python';

select pro.*
from parcial2.programador pro
where pro.cuil in (
	select des.cuil
	from parcial2.desarrolla des
	join parcial2.aplicacion ap on des.codAp=ap.codAp
	where lower(ap.lenguaje) = 'javascript')
and pro.cuil in(
	select des.cuil
	from parcial2.desarrolla des
	join parcial2.aplicacion ap on des.codAp=ap.codAp
	where lower(ap.lenguaje) = 'python');

select pro.*
from parcial2.programador pro
where exists (
	select *
	from parcial2.desarrolla des
	join parcial2.aplicacion ap on des.codAp=ap.codAp
	where pro.cuil=des.cuil and lower(ap.lenguaje) = 'javascript')
and exists(
	select des.cuil
	from parcial2.desarrolla des
	join parcial2.aplicacion ap on des.codAp=ap.codAp
	where pro.cuil=des.cuil and lower(ap.lenguaje) = 'python');

--2)
select ap.nomAP, count(distinct des.cuil) as cant
from parcial2.aplicacion ap
join parcial2.desarrolla des on ap.codAp=des.codAp
where extract(year from ap.Fcrea)=2023
group by ap.nomAp;

--3)
select pro.*
from parcial2.programador pro
where not exists (
	select ap.*
	from parcial2.aplicacion ap
	where not exists (
		select des.*
		from parcial2.desarrolla des
		where pro.cuil=des.cuil and ap.codAp=des.codAp));

select *
from parcial2.aplicacion;

select pro.NyAp, count(distinct des.codAp) as cant
from parcial2.programador pro
join parcial2.desarrolla des on pro.cuil=des.cuil
group by pro.NyAp;

INSERT INTO parcial2.desarrolla VALUES (2, '201', '2023-01-11', 50);
INSERT INTO parcial2.desarrolla VALUES (4, '201', '2023-01-13', 50);
INSERT INTO parcial2.desarrolla VALUES (5, '201', '2023-01-14', 50);
INSERT INTO parcial2.desarrolla VALUES (6, '201', '2023-01-15');

--4)
select ap.codAp, ap.lenguaje
from parcial2.aplicacion ap
where exists (
	select *
	from parcial2.desarrolla des
	where des.codAp=ap.codAp)
and not exists (
	select *
	from parcial2.desarrolla des
	join parcial2.programador pro on des.cuil=pro.cuil
	where des.codAp = ap.codAp and lower(pro.paisO) not like '%argentina');

select ap.codAp, ap.lenguaje
from parcial2.aplicacion ap
where exists (
	select *
	from parcial2.desarrolla des
	join parcial2.programador pro on des.cuil=pro.cuil
	where des.codAp = ap.codAp and lower(pro.paisO) like '%argentina')
and not exists (
	select *
	from parcial2.desarrolla des
	join parcial2.programador pro on des.cuil=pro.cuil
	where des.codAp = ap.codAp and lower(pro.paisO) not like '%argentina');

INSERT INTO parcial2.aplicacion VALUES (7, 'App Argentina', '2024-06-11', 'Python', 10000);
INSERT INTO parcial2.desarrolla VALUES (7, '201', '2024-06-11', 50); -- Ana Torres (Argentina)
INSERT INTO parcial2.desarrolla VALUES (7, '205', '2024-06-11', 50); -- Juan Rojas (Argentina)

--5)
select pro.cuil, pro.paisO
from parcial2.programador pro
where lower(pro.paisO) like '%argentina%' or lower(pro.paisO) like '%chile%' or lower(pro.paisO) like '%bolivia%'
and exists (
	select *
	from parcial2.desarrolla des
	where des.cuil=pro.cuil)
order by pro.paisO;