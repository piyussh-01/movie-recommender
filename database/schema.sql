-- WARNING: this resets movie_db (saved ratings are deleted if you run it again)
DROP DATABASE IF EXISTS movie_db;
CREATE DATABASE movie_db CHARACTER SET utf8mb4;
USE movie_db;

CREATE TABLE movies (
    id       INT PRIMARY KEY,
    title    VARCHAR(150) NOT NULL,
    year     INT NOT NULL,
    director VARCHAR(100) NOT NULL
);

CREATE TABLE genres (
    id   INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE movie_genres (
    movie_id INT NOT NULL,
    genre_id INT NOT NULL,
    PRIMARY KEY (movie_id, genre_id),
    FOREIGN KEY (movie_id) REFERENCES movies(id) ON DELETE CASCADE,
    FOREIGN KEY (genre_id) REFERENCES genres(id) ON DELETE CASCADE
);

CREATE TABLE ratings (
    movie_id INT PRIMARY KEY,
    stars    TINYINT NOT NULL CHECK (stars BETWEEN 1 AND 5),
    FOREIGN KEY (movie_id) REFERENCES movies(id) ON DELETE CASCADE
);

INSERT INTO genres (id, name) VALUES
(1,'Action'),(2,'Adventure'),(3,'Animation'),(4,'Comedy'),(5,'Crime'),
(6,'Drama'),(7,'Romance'),(8,'Sci-Fi'),(9,'Thriller'),(10,'Sport');

INSERT INTO movies (id, title, year, director) VALUES
(1,'Inception',2010,'Christopher Nolan'),
(2,'Interstellar',2014,'Christopher Nolan'),
(3,'The Dark Knight',2008,'Christopher Nolan'),
(4,'The Matrix',1999,'The Wachowskis'),
(5,'The Martian',2015,'Ridley Scott'),
(6,'Gladiator',2000,'Ridley Scott'),
(7,'3 Idiots',2009,'Rajkumar Hirani'),
(8,'PK',2014,'Rajkumar Hirani'),
(9,'Munna Bhai M.B.B.S.',2003,'Rajkumar Hirani'),
(10,'Dangal',2016,'Nitesh Tiwari'),
(11,'Chhichhore',2019,'Nitesh Tiwari'),
(12,'Lagaan',2001,'Ashutosh Gowariker'),
(13,'Zindagi Na Milegi Dobara',2011,'Zoya Akhtar'),
(14,'Dil Chahta Hai',2001,'Farhan Akhtar'),
(15,'Andhadhun',2018,'Sriram Raghavan'),
(16,'Drishyam',2015,'Nishikant Kamat'),
(17,'Baahubali: The Beginning',2015,'S. S. Rajamouli'),
(18,'RRR',2022,'S. S. Rajamouli'),
(19,'Toy Story',1995,'John Lasseter'),
(20,'Up',2009,'Pete Docter'),
(21,'Inside Out',2015,'Pete Docter'),
(22,'Titanic',1997,'James Cameron'),
(23,'Avatar',2009,'James Cameron'),
(24,'Pulp Fiction',1994,'Quentin Tarantino');

INSERT INTO movie_genres (movie_id, genre_id) VALUES
(1,1),(1,8),(1,9),
(2,2),(2,6),(2,8),
(3,1),(3,5),(3,9),
(4,1),(4,8),
(5,2),(5,6),(5,8),
(6,1),(6,2),(6,6),
(7,4),(7,6),
(8,4),(8,6),(8,8),
(9,4),(9,6),
(10,6),(10,10),
(11,4),(11,6),(11,10),
(12,6),(12,10),(12,2),
(13,2),(13,4),(13,6),
(14,4),(14,6),(14,7),
(15,5),(15,9),(15,4),
(16,5),(16,6),(16,9),
(17,1),(17,2),(17,6),
(18,1),(18,6),
(19,3),(19,2),(19,4),
(20,3),(20,2),(20,4),
(21,3),(21,4),(21,6),
(22,6),(22,7),
(23,1),(23,2),(23,8),
(24,5),(24,6);
