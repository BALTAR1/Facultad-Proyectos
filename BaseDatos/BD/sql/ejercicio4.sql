create schema ej4

create table ej4.obra(
co int primary key,
descr varchar(50),
direc varchar(50),
zona varchar(15),
empCon varchar(30)
);

create table ej4.material(
cm int primary key,
descr varchar(50),
precio float
);

create table ej4.ferreteria(
cuit varchar(20) primary key,
nom varchar(30),
direc varchar(50),
zona varchar(20),
tel varchar(30)
);

create table ej4.pedido(
co int references ej4.obra(co),
cm int references ej4.material(cm),
cuit varchar(20) references ej4.ferreteria(cuit),
fecha date,
primary key (co, cm, cuit, fecha),
cant int
);

copy ej4.obra 
from 'C:\Program Files\PostgreSQL\17\lib\obras.csv'
with (Format csv, header);

copy ej4.material
from 'C:\Program Files\PostgreSQL\17\lib\materiales.csv'
with (format csv, header);

copy ej4.ferreteria
from 'C:\Program Files\PostgreSQL\17\lib\ferreterias.csv'
with (format csv, header);

copy ej4.pedido
from 'C:\Program Files\PostgreSQL\17\lib\pedidos.csv'
with (format csv, header);

--consultas
--1)
select descr
from ej4.material m
join ej4.pedido p on m.cm=p.cm
where p.fecha = '06/06/2020';

--2)
select distinct o.descr, m.descr
from ej4.obra o
join ej4.pedido p on o.co=p.co
join ej4.material m on p.cm=m.cm
order by o.descr;

--3)
select o.descr, m.descr
from ej4.obra o
left join ej4.pedido p on o.co=p.co
left join ej4.material m on p.cm=m.cm;

--4)
select sum(p.cant) as cant
from ej4.material m
join ej4.pedido p on m.cm=p.cm
join ej4.ferreteria f on p.cuit=f.cuit
where m.descr='Bolsas de Cal' and f.nom='MR S.A.';

--5)
select count(distinct p.co) as cant
from ej4.pedido p
join ej4.ferreteria f on p.cuit=f.cuit
where f.nom='MR S.A.';

--6)
select cm, co, sum(cant) as cant
from ej4.pedido
group by cm, co;

--7)
select m.descr
from ej4.material m
join ej4.pedido p on m.cm=p.cm
group by m.descr
having avg(p.cant)>320;

--8)
select m.descr
from ej4.material m
join ej4.pedido p on m.cm=p.cm
group by m.descr
order by sum(p.cant) asc
limit 1;

--9)
select o.descr
from ej4.obra o
join ej4.pedido p on o.co=p.co
join ej4.material m on p.cm=m.cm
where lower(m.descr) like '%pintura%';

--10)
select o.descr
from ej4.obra o
where not exists (
	select p.co
	from ej4.pedido p
	join ej4.ferreteria f on p.cuit=f.cuit
	where p.co=o.co and lower(f.nom) not like '%mr s.a.%');

--11)
select m.descr
from ej4.material m
where not exists(
	select o.co
	from ej4.obra o
	where not exists(
		select p.co, p.cm
		from ej4.pedido p
		where p.cm = m.cm and p.co = o.co));

insert into ej4.pedido values(5,101,'30712345678','2022-06-11',20); --ninguno cumplia la condicion

--actualizacion
--12)
update ej4.ferreteria 
set tel=4312548
where lower(nom) like '%ferreteria san ignacio%';

--13)
delete from ej4.material 
where lower(descr) like '%cemento avellaneda%';
