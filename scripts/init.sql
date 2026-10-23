-- 1. Crear base de datos para la Agenda
CREATE DATABASE IF NOT EXISTS agenda_db 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

-- 2. Crear usuario local con contraseña
CREATE USER IF NOT EXISTS 'admin_agenda'@'localhost' 
IDENTIFIED BY 'AgendaPass2026!';

-- 3. Otorgar permisos sobre la base de datos
GRANT ALL PRIVILEGES ON agenda_db.* TO 'admin_agenda'@'localhost';

-- 4. Aplicar cambios de privilegios
FLUSH PRIVILEGES;