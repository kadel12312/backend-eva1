-- =====================================================
-- Script 2: Creación de usuario y asignación de permisos
-- Proyecto: Agenda Personal Inteligente
-- Ejecutar como usuario root DESPUÉS del script 01
-- =====================================================

-- 1. Crear usuario local con contraseña
CREATE USER IF NOT EXISTS 'admin_agenda'@'localhost'
IDENTIFIED BY 'AgendaPass2026!';

-- 2. Otorgar permisos solo sobre la base de datos del proyecto
GRANT ALL PRIVILEGES ON agenda_db.* TO 'admin_agenda'@'localhost';

-- 3. Aplicar cambios de privilegios
FLUSH PRIVILEGES;
