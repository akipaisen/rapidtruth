-- Separate empty database for Evolution API's Prisma migrations
-- (must not share a database with our app tables)
CREATE DATABASE evolution_db;
GRANT ALL PRIVILEGES ON DATABASE evolution_db TO rapidtruth;
