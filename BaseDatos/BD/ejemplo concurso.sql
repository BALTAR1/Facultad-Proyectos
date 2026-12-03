-- Creacion de tablas
create table sucursal (
    nomS varchar(50) primary key,
    calleS varchar(50),
    numS int,
    orS char(1)
);

create table tel (
    nomS varchar(50),
    tel varchar(20),
    primary key (nomS, tel),
    foreign key (nomS) references sucursal(nomS)
);

create table pedido (
    numP int,
    nomS varchar(50),
    nomC varchar(50),
    depC varchar(50),
    primary key (numP, nomS),
    foreign key (nomS) references sucursal(nomS)
);

create table producto (
    codP varchar(10) primary key,
    nomP varchar(50),
    tipo varchar(30),
    precioA int
);

create table tiene (
    numP int,
    nomS varchar(50),
    codP varchar(10),
    cant int,
    precio int,
    primary key (numP, nomS, codP),
    foreign key (numP, nomS) references pedido(numP, nomS),
    foreign key (codP) references producto(codP)
);

-- Inserciones
insert into sucursal values
('SucursalCentro','SanMartin',123,'A'),
('SucursalPocito','Pocito',10,'B'),
('SucursalRivadavia','Rivadavia',45,'C');

insert into tel values
('SucursalCentro','261-123456'),
('SucursalCentro','261-654321'),
('SucursalPocito','264-111111'),
('SucursalRivadavia','264-222222');

insert into pedido values
(1,'SucursalCentro','Juan Perez','Pocito'),
(2,'SucursalCentro','Ana Lopez','Rivadavia'),
(3,'SucursalCentro','Carlos Diaz','Pocito'),
(4,'SucursalPocito','Maria Gomez','Rawson'),
(5,'SucursalRivadavia','Jose Ruiz','Rawson');

insert into producto values
('P1','Pan','Alimento',100),
('P2','Leche','Lacteo',120),
('P3','Queso','Lacteo',150),
('P4','Detergente','Limpieza',200),
('P5','Jabon','Higiene',80),
('P6','Alcohol','Higiene',90);

insert into tiene values
(1,'SucursalCentro','P1',2,200),
(1,'SucursalCentro','P2',1,120),
(2,'SucursalCentro','P1',1,100),
(2,'SucursalCentro','P3',1,150),
(2,'SucursalCentro','P5',2,160),
(3,'SucursalCentro','P4',1,200),
(4,'SucursalPocito','P5',1,80),
(4,'SucursalPocito','P6',2,180),
(5,'SucursalRivadavia','P5',1,80),
(5,'SucursalRivadavia','P6',1,90);

-- Consultas
-- Nombre de clientes que hayan pedido pan y leche (interseccion)
-- Intersect
select pe.nomC
from pedido pe
join tiene ti on pe.numP=ti.numP and pe.nomS=ti.nomS
natural join producto pro
where pro.nomP='Pan'
intersect
select pe.nomC
from pedido pe
join tiene ti on pe.numP=ti.numP and pe.nomS=ti.nomS
natural join producto pro
where pro.nomP='Leche';

-- Exists
select pe.nomC
from pedido pe
where exists (
	select *
	from tiene ti
	join producto pro on ti.codP=pro.codP
	where ti.numP=pe.numP and ti.nomS=pe.nomS and pro.nomP='Pan')
and exists (
	select *
	from tiene ti
	join producto pro on ti.codP=pro.codP
	where ti.numP=pe.numP and ti.nomS=pe.nomS and pro.nomP='Leche');

-- In
select pe.nomC
from pedido pe
where (pe.numP, pe.nomS) in (
	select ti.numP, ti.nomS
	from tiene ti
	join producto pro on ti.codP=pro.codP
	where pro.nomP='Pan')
and (pe.numP, pe.nomS) in (
	select ti.numP, ti.nomS
	from tiene ti
	join producto pro on ti.codP=pro.codP
	where pro.nomP='Leche');

-- Nombre de clientes de Pocito y Rivadavia (union)
select pe.nomC
from pedido pe
where pe.depC='Pocito'
union
select pe.nomC
from pedido pe
where pe.depC='Rivadavia';

-- Pedidos que no tengan productos de limpieza (diferencia)
-- Except
select pe.*
from pedido pe
except
select pe.*
from pedido pe
join tiene ti on pe.numP=ti.numP and pe.nomS=ti.nomS
natural join producto pro
where pro.tipo='Limpieza'
order by numP;

-- Not Exists
select pe.*
from pedido pe 
where not exists (
	select *
	from tiene ti
	natural join producto pro
	where pro.tipo='Limpieza' and ti.numP=pe.numP and ti.nomS=pe.nomS)
order by pe.numP;

-- Cantidad de pedidos por sucursal (agrupamiento)
select pe.nomS, count(numP) as cant
from pedido pe
group by pe.nomS;

-- Nombre de sucursales que hayan tenido pedidos con todos los productos higiene (division)
select distinct pe.nomS
from pedido pe
where not exists (
    select pro.codP
    from producto pro
    where pro.tipo='Higiene' and not exists (
		select *
		from tiene ti
		where ti.numP=pe.numP and ti.nomS=pe.nomS and ti.codP=pro.codP));

-- Combinaciones posibles entre sucursales y productos, para ver qué stock podría ofrecerse en cada sucursal (producto)
select suc.nomS, pro.nomP
from sucursal suc, producto pro
order by suc.nomS;	