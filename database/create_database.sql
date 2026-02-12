-- Script de creación de base de datos MySQL
-- Dashboard de Datos

-- Crear base de datos
CREATE DATABASE IF NOT EXISTS dashboard_db 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

-- Seleccionar la base de datos
USE dashboard_db;

-- Crear usuario (opcional pero recomendado)
-- NOTA: Cambia 'tu_password_seguro' por una contraseña real
CREATE USER IF NOT EXISTS 'dashboard_user'@'localhost' IDENTIFIED BY 'tu_password_seguro';

-- Otorgar privilegios
GRANT ALL PRIVILEGES ON dashboard_db.* TO 'dashboard_user'@'localhost';

-- Aplicar cambios
FLUSH PRIVILEGES;

-- Mostrar información
SELECT 
    'Base de datos creada exitosamente' AS Status,
    DATABASE() AS 'Base de Datos Actual';

-- Verificar las tablas (ejecutar después de hacer las migraciones de Django)
-- SHOW TABLES;
