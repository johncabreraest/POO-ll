USE paquetes_db;

-- 5 clientes
INSERT INTO clientes (nombre, correo, telefono) VALUES
('Ana Pérez', 'ana.perez@mail.com', '0991112233'),
('Luis Mora', 'luis.mora@mail.com', '0982223344'),
('Rosa Quito', 'rosa.quito@mail.com', '0973334455'),
('Carlos Vega', 'carlos.vega@mail.com', '0964445566'),
('María León', 'maria.leon@mail.com', '0955556677');

-- 5 paquetes (incluye los 2 iniciales de tu caso)
INSERT INTO paquetes (destino, precio, cupos) VALUES
('Galápagos', 950.00, 20),
('Montañita', 180.00, 30),
('Baños de Agua Santa', 120.00, 25),
('Cuenca - Cajas', 95.00, 15),
('Mindo', 110.00, 18);

-- 5 reservas
INSERT INTO reservas (id_cliente, codigo_paquete, cantidad, fecha) VALUES
(1, 1, 2, '2026-12-22'),
(2, 2, 4, '2026-12-23'),
(3, 3, 1, '2026-12-24'),
(4, 4, 3, '2026-12-25'),
(5, 5, 2, '2026-12-26');

-- Verificación rápida
SELECT * FROM clientes;
SELECT * FROM paquetes;
SELECT * FROM reservas;
