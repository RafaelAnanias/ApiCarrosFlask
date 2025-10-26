CREATE DATABASE IF NOT EXISTS Pycodebr;

USE Pycodebr;

CREATE TABLE IF NOT EXISTS carros (
    id integer NOT NULL AUTO_INCREMENT,
    marca varchar(100),
    modelo varchar(100),
    ano integer,
    PRIMARY KEY (id)
);

SET character_set_client = utf8;    
SET character_set_connection = utf8;
SET character_set_results = utf8;
SET collation_connection = utf8_general_ci;

-- Inserir dados apenas se a tabela estiver vazia (opcional)
INSERT INTO carros (marca, modelo, ano) 
SELECT * FROM (SELECT 'Fiat', 'Marea', 1999) AS tmp
WHERE NOT EXISTS (SELECT * FROM carros);

INSERT INTO carros (marca, modelo, ano)
SELECT * FROM (SELECT 'Fiat', 'Uno', 1992) AS tmp
WHERE NOT EXISTS (SELECT * FROM carros);

INSERT INTO carros (marca, modelo, ano)
SELECT * FROM (SELECT 'Ford', 'Escort', 1995) AS tmp
WHERE NOT EXISTS (SELECT * FROM carros);

INSERT INTO carros (marca, modelo, ano)
SELECT * FROM (SELECT 'Chevrolet', 'Chevette', 1978) AS tmp
WHERE NOT EXISTS (SELECT * FROM carros);

INSERT INTO carros (marca, modelo, ano)
SELECT * FROM (SELECT 'Volkswagem', 'Fusca', 1962) AS tmp
WHERE NOT EXISTS (SELECT * FROM carros);