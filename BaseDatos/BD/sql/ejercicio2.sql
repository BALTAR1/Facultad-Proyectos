create schema ej2

create table ej2.factura(
nroF int primary key,
cuil varchar(15),
fecha date
);

create table ej2.rubro(
nomR varchar(30) primary key,
condicionAlm varchar(50)
);

create table ej2.producto(
codP int primary key,
nomP varchar(30),
precioA float,
nomR varchar(30),
foreign key (nomR) references ej2.rubro(nomR)
);

create table ej2.contiene(
codP int,
nroF int,
primary key (codP, nroF),
cant int,
precioV float,
foreign key (codP) references ej2.producto(codP),
foreign key (nroF) references ej2.factura(nroF)
);

insert into ej2.factura values
(1001, '20-12345678-9', '2023-02-10'),
(1002, '23-98765432-1', '2023-05-11'), --mayo
(1003, '20-12345678-9', '2023-05-12'), --mayo
(1004, '27-55556666-7', '2023-05-13'), --mayo
(1005, '23-98765432-1', '2023-06-14'),
(1006, '20-33445566-7', '2023-08-15'); --bebidas

insert into ej2.rubro values
('Lacteos', 'Refrigerado'),
('Frescos', 'Refrigerado'),
('Secos', 'Ambiente'),
('Congelados', 'Frio'),
('Panificados', 'Ambiente'),
('Bebidas', 'Frio');

insert into ej2.producto values
(1, 'Leche Entera', 950.75, 'Lacteos'),
(2, 'Yogurt La Serenisima', 2500.00, 'Lacteos'),
(3, 'Pan', 1350.50, 'Panificados'),
(4, 'Manteca', 1200.00, 'Lacteos'),
(5, 'Helado', 7100.25, 'Congelados'),
(6, 'Gaseosa Cola 2L', 3500.00, 'Bebidas'),
(7, 'Agua Mineral', 1500.00, 'Bebidas');

insert into ej2.contiene values
(1, 1001, 1, 899.99),
(3, 1001, 5, 1200.00),
(2, 1001, 3, 2000.00),

(2, 1002, 10, 2100.00),
(7, 1002, 5, 1150.00),

(5, 1003, 3, 5000.00),
(6, 1003, 1, 3000.00),

(4, 1004, 4, 1200.00),
(1, 1004, 2, 750.00),

(1, 1005, 1, 850.00),
(6, 1005, 2, 3339.99),

(6, 1006, 6, 3440.00),
(7, 1006, 4, 1200.00);

select * from ej2.factura;
select * from ej2.rubro;
select * from ej2.producto;
select * from ej2.contiene;

--consultas
--funciona pero no recomendada por el natural join
select nomP
from ej2.producto
where codP in (
	select codP 
	from ej2.contiene 
	natural join (
		select nroF 
		from ej2.factura 
		where extract(year from fecha)=2023 and extract(month from fecha)=05));

--mejor
select nomP
from ej2.producto
where codP in (
	select c.codP
	from ej2.contiene c
	join ej2.factura f on c.nroF=f.nroF
	where extract(year from fecha)=2023 and extract(month from fecha)=05
);

select nroF, fecha
from ej2.factura
where nroF in(
	select c.nroF
	from ej2.contiene c
	join ej2.producto p on c.codP=p.codP
	where nomR='Lacteos'
);

select p.nomP, sum(c.cant) as cant
from ej2.producto p
join ej2.contiene c on p.codP=c.codP
join ej2.factura f on c.nroF=f.nroF
where extract(year from f.fecha)=2023
group by p.nomP;

select p.nomP
from ej2.producto p
join ej2.contiene c on p.codP=c.codP
group by p.nomP
order by sum(c.cant) desc
limit 1;



--actualización
insert into ej2.producto values (8, 'Arroz Fino', 1580.50, 'Secos');

update ej2.producto set precioA=3550 where nomP='Yogurt La Serenisima';

delete from ej2.producto where nomP='Gaseosa Cola 2L';
