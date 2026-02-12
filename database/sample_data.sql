-- Datos de ejemplo para el Dashboard
-- Ejecutar después de las migraciones de Django

USE dashboard_db;

-- Insertar categorías
INSERT INTO categories (name, description, is_active, created_at, updated_at) VALUES
('Electrónica', 'Dispositivos y componentes electrónicos', 1, NOW(), NOW()),
('Ropa', 'Prendas de vestir y accesorios', 1, NOW(), NOW()),
('Alimentos', 'Productos alimenticios y bebidas', 1, NOW(), NOW()),
('Hogar', 'Artículos para el hogar y decoración', 1, NOW(), NOW()),
('Deportes', 'Equipamiento y ropa deportiva', 1, NOW(), NOW());

-- Insertar productos
INSERT INTO products (name, category_id, description, price, stock, sku, is_active, created_at, updated_at) VALUES
-- Electrónica
('Laptop HP 15"', 1, 'Laptop HP con procesador Intel i5, 8GB RAM, 256GB SSD', 12999.99, 15, 'ELEC-LAP-001', 1, NOW(), NOW()),
('Mouse Inalámbrico', 1, 'Mouse ergonómico inalámbrico con batería recargable', 299.99, 50, 'ELEC-MOU-002', 1, NOW(), NOW()),
('Teclado Mecánico', 1, 'Teclado mecánico RGB para gaming', 899.99, 25, 'ELEC-TEC-003', 1, NOW(), NOW()),
('Audífonos Bluetooth', 1, 'Audífonos inalámbricos con cancelación de ruido', 1599.99, 8, 'ELEC-AUD-004', 1, NOW(), NOW()),

-- Ropa
('Playera Básica', 2, 'Playera 100% algodón, varios colores', 199.99, 100, 'ROPA-PLA-001', 1, NOW(), NOW()),
('Jeans Mezclilla', 2, 'Jeans de mezclilla corte clásico', 499.99, 60, 'ROPA-JEA-002', 1, NOW(), NOW()),
('Sudadera con Capucha', 2, 'Sudadera cómoda para invierno', 399.99, 40, 'ROPA-SUD-003', 1, NOW(), NOW()),

-- Alimentos
('Café Premium 500g', 3, 'Café molido de altura, tueste medio', 159.99, 80, 'ALIM-CAF-001', 1, NOW(), NOW()),
('Galletas de Avena', 3, 'Paquete de galletas integrales', 45.99, 120, 'ALIM-GAL-002', 1, NOW(), NOW()),
('Aceite de Oliva', 3, 'Aceite extra virgen 500ml', 189.99, 45, 'ALIM-ACE-003', 1, NOW(), NOW()),

-- Hogar
('Juego de Sábanas', 4, 'Sábanas matrimoniales 100% algodón', 599.99, 30, 'HOGA-SAB-001', 1, NOW(), NOW()),
('Lámpara de Mesa', 4, 'Lámpara LED moderna para escritorio', 349.99, 5, 'HOGA-LAM-002', 1, NOW(), NOW()),
('Cojines Decorativos', 4, 'Set de 2 cojines decorativos', 249.99, 40, 'HOGA-COJ-003', 1, NOW(), NOW()),

-- Deportes
('Balón de Fútbol', 5, 'Balón profesional tamaño 5', 399.99, 35, 'DEPO-BAL-001', 1, NOW(), NOW()),
('Pesas 5kg (Par)', 5, 'Par de mancuernas de 5kg', 499.99, 20, 'DEPO-PES-002', 1, NOW(), NOW()),
('Yoga Mat', 5, 'Tapete para yoga antideslizante', 299.99, 50, 'DEPO-YOG-003', 1, NOW(), NOW());

-- Insertar ventas de ejemplo
INSERT INTO sales (product_id, quantity, unit_price, total, sale_date, customer_name, notes) VALUES
-- Ventas recientes
(1, 2, 12999.99, 25999.98, DATE_SUB(NOW(), INTERVAL 1 DAY), 'Juan Pérez', 'Venta corporativa'),
(2, 5, 299.99, 1499.95, DATE_SUB(NOW(), INTERVAL 1 DAY), 'María García', ''),
(5, 10, 199.99, 1999.90, DATE_SUB(NOW(), INTERVAL 2 DAY), 'Carlos López', 'Pedido al mayoreo'),
(8, 15, 159.99, 2399.85, DATE_SUB(NOW(), INTERVAL 2 DAY), 'Ana Martínez', ''),
(3, 3, 899.99, 2699.97, DATE_SUB(NOW(), INTERVAL 3 DAY), 'Pedro Sánchez', 'Cliente frecuente'),
(4, 2, 1599.99, 3199.98, DATE_SUB(NOW(), INTERVAL 3 DAY), 'Laura Fernández', ''),
(6, 8, 499.99, 3999.92, DATE_SUB(NOW(), INTERVAL 4 DAY), 'Roberto Díaz', ''),
(9, 20, 45.99, 919.80, DATE_SUB(NOW(), INTERVAL 4 DAY), 'Sofía Ramírez', 'Compra para evento'),
(11, 4, 349.99, 1399.96, DATE_SUB(NOW(), INTERVAL 5 DAY), 'Diego Torres', ''),
(14, 6, 399.99, 2399.94, DATE_SUB(NOW(), INTERVAL 5 DAY), 'Valentina Cruz', 'Equipo deportivo'),
(7, 5, 399.99, 1999.95, DATE_SUB(NOW(), INTERVAL 6 DAY), 'Andrés Morales', ''),
(10, 10, 189.99, 1899.90, DATE_SUB(NOW(), INTERVAL 6 DAY), 'Camila Ortiz', 'Pedido especial'),
(13, 3, 249.99, 749.97, DATE_SUB(NOW(), INTERVAL 7 DAY), 'Gabriel Ruiz', ''),
(15, 8, 499.99, 3999.92, DATE_SUB(NOW(), INTERVAL 7 DAY), 'Isabella Vargas', 'Gimnasio');

-- Verificar datos insertados
SELECT 'Categorías creadas:' AS Info, COUNT(*) AS Total FROM categories;
SELECT 'Productos creados:' AS Info, COUNT(*) AS Total FROM products;
SELECT 'Ventas creadas:' AS Info, COUNT(*) AS Total FROM sales;
