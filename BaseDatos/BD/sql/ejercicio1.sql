create schema ej1

create table ej1.ciu1(
idCiu int primary key,
nomCiu varchar(50) not null,
cantHab int default 0
);

create table ej1.pers1(
cuil varchar(15) primary key,
nom varchar(50),
idCiu int,
edad int check (edad>0),
trabaja varchar(2) default 'si',
foreign key (idCiu) references ej1.ciu1(idCiu)
on update cascade
on delete restrict
);

INSERT INTO ej1.ciu1 VALUES (1, 'Buenos Aires', 3000000); 
INSERT INTO ej1.ciu1 VALUES (2, 'Rosario', null); 

delete from ej1.ciu1 where idCiu=2;

INSERT INTO ej1.ciu1 VALUES (2, 'Rosario'); 

INSERT INTO ej1.ciu1 VALUES (3, 'San Juan', 822853); 
INSERT INTO ej1.ciu1 VALUES (4, 'Mendoza',  2043540); 

INSERT INTO ej1.pers1  VALUES 
('20-11111111-1', 'Juan Perez', 1, 35, 'si'), 
('27-22222222-2', 'Ana Gomez', 2, 28, 'no'), 
('23-33333333-3', 'Carlos Diaz', 1, 40, 'si'), 
('25-44444444-4', 'María Lopez', 3, 22, 'no');

INSERT INTO ej1.pers1  VALUES ('20-55555555-1', 'Juan Sanchez', 10, 35, 'si'); 

update ej1.ciu1 set cantHab=2043540 where idCiu=4;

select * from ej1.ciu1;
select * from ej1.pers1;

delete from ej1.ciu1 where idCiu=1;

update ej1.ciu1 set idCiu=10 where idCiu=1;

INSERT INTO ej1.pers1  VALUES ('20-66666666-1', 'Ignacio Perez', 10, 33); 
