create schema ej3

--profe
CREATE TABLE ej3.pers (
    correo VARCHAR(50) PRIMARY KEY,
    nomU VARCHAR(30) NOT NULL,
    nombre VARCHAR(50) NOT NULL
);

CREATE TABLE ej3.curso (
    nom VARCHAR(30) PRIMARY KEY,
    cH INTEGER NOT NULL CHECK (cH > 0)
);

CREATE TABLE ej3.dicta (
    correo VARCHAR(50) REFERENCES ej3.pers(correo),
    nom VARCHAR(30) REFERENCES ej3.curso(nom),
    PRIMARY KEY (correo, nom)
);

CREATE TABLE ej3.insc (
    correo VARCHAR(50) REFERENCES ej3.pers(correo),
    nom VARCHAR(30) REFERENCES ej3.curso(nom),
    correoD VARCHAR(50) REFERENCES ej3.pers(correo),
    nota NUMERIC(4,2) CHECK (nota >= 0 AND nota <= 10),
    PRIMARY KEY (correo, nom),
    FOREIGN KEY (correoD, nom) REFERENCES ej3.dicta(correo, nom)
);

CREATE TABLE ej3.temas (
    nom VARCHAR(30) REFERENCES ej3.curso(nom),
    tema VARCHAR(100) NOT NULL,
    PRIMARY KEY (nom, tema)
);

--mio
create table ej3.pers(
correo varchar(30) primary key,
nomU varchar(15),
nombre varchar(30)
);

create table ej3.curso(
nom varchar(30) primary key,
cH int
);

create table ej3.insc(
correo varchar(30),
nom varchar(30),
primary key (correo, nom),
correoD varchar(30),
nota int,
foreign key (correo) references ej3.pers(correo),
foreign key (nom) references ej3.curso(nom)
);

create table ej3.dicta(
correo varchar(30),
nom varchar(30),
primary key (correo, nom),
foreign key (correo) references ej3.pers(correo),
foreign key (nom) references ej3.curso(nom)
);

create table ej3.temas(
nom varchar(30),
tema varchar(50),
primary key (nom, tema),
foreign key (nom) references ej3.curso(nom)
);

INSERT INTO ej3.pers VALUES 
('pedroibañez@yahoo.com.ar', 'pedro_i', 'Pedro Ibañez'),
('mlopez@gmail.com', 'mlopez', 'María López'),
('rperez@hotmail.com', 'rperez', 'Roberto Pérez'),
('anagarcia@gmail.com', 'anagarcia', 'Ana García'),
('jgomez@outlook.com', 'jgomez', 'Juan Gómez'),
('carmenv@gmail.com', 'carmenv', 'Carmen Vázquez'),
('luisf@yahoo.com', 'luisf', 'Luis Fernández'),
('rosam@gmail.com', 'rosam', 'Rosa Martínez'),
('rosap@yahoo.com.ar', 'rosap', 'Rosa Paredes'),
('carlosr@gmail.com', 'carlosr', 'Carlos Rodríguez'),
('mariaf@hotmail.com', 'mariaf', 'María Fernández'),
('davidm@yahoo.com', 'davidm', 'David Martínez');

INSERT INTO ej3.curso VALUES 
('Python I', 30),
('Python II', 45),
('Java I', 40),
('Java II', 50),
('Ruby', 40),
('Ruby I', 25),
('Kotlin I', 35),
('JavaScript', 30),
('PHP', 25),
('C++', 55);

INSERT INTO ej3.dicta VALUES 
('pedroibañez@yahoo.com.ar', 'Python I'),
('pedroibañez@yahoo.com.ar', 'Python II'),
('mlopez@gmail.com', 'Java I'),
('mlopez@gmail.com', 'Java II'),
('rperez@hotmail.com', 'Ruby'),
('rperez@hotmail.com', 'Ruby I'),
('anagarcia@gmail.com', 'Kotlin I'),
('jgomez@outlook.com', 'JavaScript'),
('carmenv@gmail.com', 'PHP'),
('luisf@yahoo.com', 'C++');

INSERT INTO ej3.insc VALUES 
('rosam@gmail.com', 'Python I', 'pedroibañez@yahoo.com.ar', 8.5),
('rosam@gmail.com', 'Python II', 'pedroibañez@yahoo.com.ar', 7.8),
('rosap@yahoo.com.ar', 'Python I', 'pedroibañez@yahoo.com.ar', 9.0),
('carlosr@gmail.com', 'Python I', 'pedroibañez@yahoo.com.ar', 7.0),
('carlosr@gmail.com', 'Java I', 'mlopez@gmail.com', 8.2),
('mariaf@hotmail.com', 'Java I', 'mlopez@gmail.com', 9.5),
('mariaf@hotmail.com', 'Java II', 'mlopez@gmail.com', 8.7),
('davidm@yahoo.com', 'Ruby', 'rperez@hotmail.com', 7.5),
('pedroibañez@yahoo.com.ar', 'Java I', 'mlopez@gmail.com', 9.2),
('mlopez@gmail.com', 'Python I', 'pedroibañez@yahoo.com.ar', 8.9);

INSERT INTO ej3.temas VALUES 
('Python I', 'Introducción a Python'),
('Python I', 'Estructuras de datos básicas'),
('Python II', 'Programación orientada a objetos'),
('Python II', 'Módulos y paquetes'),
('Java I', 'Fundamentos de Java'),
('Java II', 'Interfaces gráficas con Swing'),
('Ruby', 'Sintaxis básica'),
('Ruby I', 'Introducción a Ruby'),
('Kotlin I', 'Fundamentos de Kotlin'),
('JavaScript', 'DOM y eventos'),
('PHP', 'Conexión a bases de datos'),
('C++', 'Punteros y memoria dinámica');

--actualización
update ej3.curso 
set cH=60 
where nom='Ruby';

delete from ej3.curso 
where nom='Ruby I';

--consultas
--3)
select correo,nombre 
from ej3.pers;

--4)
select count(nom) as cant
from ej3.curso;

--5)
select count(distinct nom) as cant
from ej3.insc;

--6)
select max(nota)
from ej3.insc
where nom='Python I';

--7)
select nom
from ej3.curso
order by nom asc;

--8)
select distinct p.nombre, p.correo
from ej3.pers p
join ej3.insc i on i.correo=p.correo
order by p.nombre desc;

--9)
select *
from ej3.curso
where cH>40;

--10)
select *
from ej3.curso
where cH>=40 and cH<=45;

select *
from ej3.curso
where cH between 40 and 45;

--11)
select nom, cH
from ej3.curso
where cH>(
	select cH 
	from ej3.curso 
	where nom='Kotlin I')
order by cH desc;

--12)
select nom
from ej3.curso
where cH>(
	select max(c.cH) 
	from ej3.curso c
	join ej3.dicta d on c.nom=d.nom
	where correo='pedroibañez@yahoo.com.ar');

--13)
select *
from ej3.pers
where nombre like '%Rosa%';

--14)
select nom, correo, nomU, nombre
from ej3.dicta
natural join ej3.pers;

select c.nom as nombreCurso, p.*
from ej3.curso c
join ej3.dicta d on c.nom=d.nom
join ej3.pers p on d.correo=p.correo;

--15)
select c.*, p.*
from ej3.curso c
left join ej3.insc i on c.nom=i.nom
left join ej3.pers p on i.correo=p.correo
order by c.nom;

--16)
select distinct correo
from ej3.dicta
where nom='Python I' or nom='Python II';

--17)
select d1.correo
from ej3.dicta d1
where d1.nom='Python I'
intersect
select d2.correo
from ej3.dicta d2
where d2.nom='Python II';

--18)
select p.*
from ej3.pers p
join ej3.dicta d on p.correo=d.correo
group by p.correo;

--19)
select correo 
from ej3.insc
group by correo
having count(distinct nom)>1;

--20)
select correo 
from ej3.dicta
group by correo
having count(distinct nom)>1;

--21)
select p.*
from ej3.pers p
join ej3.dicta d on p.correo=d.correo
join ej3.curso c on d.nom=c.nom
where c.cH<30
group by p.correo
having count(distinct d.nom)>1;

update ej3.curso set cH=25 where nom='Ruby'; --tuve que actualizar porque ninguno cumplia la condicion

--22)
select distinct p1.*, p2.*
from ej3.insc i1
cross join ej3.insc i2
join ej3.pers p1 on i1.correo=p1.correo
join ej3.pers p2 on i2.correo=p2.correo
where i1.correo<i2.correo and i1.nom=i2.nom;

--23)


--vistas
--24)
create view ej3.cursosCortos as
select nom, cH
from ej3.curso
where ch<40;

--25)
select *
from ej3.cursosCortos;

--26)
insert into ej3.cursosCortos values ('DBA PostgreSQL', 50);

select *
from ej3.curso;

--27)
create view ej3.cursosCortosCO as
select nom, cH
from ej3.curso
where ch<40 with check option;

--28)
insert into ej3.cursosCortosCO values ('DBA Oracle', 55); --no deja

--29)
create view ej3.alumnosPython1 as
select distinct p.correo, p.nomU
from ej3.pers p
join ej3.insc i on p.correo=i.correo
join ej3.curso c on i.nom=c.nom
where lower(c.nom) like '%python i%';

--30)
select *
from ej3.alumnosPython1
where correo like '%gmail%';

--31)
create view ej3.alumnosPython2 as
select distinct p.nomU, p.nombre
from ej3.pers p
join ej3.insc i on p.correo=i.correo
join ej3.curso c on i.nom=c.nom
where lower(c.nom) like '%python ii%';

--32)
select *
from ej3.alumnosPython2;

--gestion usuario
--34)
create user alumno
with password 'alumno1';

--35)
alter user alumno
with password 'alumno';

--36)
grant select, insert
on ej3.curso
to alumno;

--37)
select grantee, table_name, privilege_type 
from information_schema.table_privileges 
where grantee = 'alumno';

--39)
revoke select
on ej3.dicta
from alumno;