CREATE DATABASE web_series_recommendation;
USE web_series_recommendation;
CREATE TABLE GENRE(
	genre_id INT PRIMARY KEY,
    genre_name VARCHAR(50));
CREATE TABLE WEB_SERIES(
	series_id INT PRIMARY KEY,
    series_name VARCHAR(100) NOT NULL,
    release_year YEAR 
    );

CREATE TABLE SERIES_GENRE (
	series_id INT REFERENCES WEB_SERIES,
    genre_id INT REFERENCES GENRE_ID);

ALTER TABLE WEB_SERIES
ADD COLUMN RATINGS FLOAT ;

CREATE TABLE User (
    UserID INT AUTO_INCREMENT PRIMARY KEY,
    UserName VARCHAR(150) NOT NULL,
    Email VARCHAR(255) NOT NULL,
    PasswordHash VARCHAR(255) NOT NULL
);

CREATE TABLE RATINGS(
	USERID INT REFERENCES USER,
    SERIES_ID INT REFERENCES WEB_SERIES,
    RATINGS FLOAT CHECK(RATINGS BETWEEN 1 AND 5)
    );

CREATE VIEW SeriesByYear AS
SELECT 
    WS.series_id,
    WS.series_name,
    WS.release_year,
    G.genre_name
FROM 
    WEB_SERIES WS
JOIN 
    SERIES_GENRE SG ON WS.series_id = SG.series_id
JOIN 
    GENRE G ON SG.genre_id = G.genre_id
WHERE 
    WS.release_year = 2023;

CREATE VIEW TopRatedWebSeries AS
SELECT * from WEB_SERIES ORDER BY RATINGS DESC;

CREATE VIEW MostRecentWebSeries AS
SELECT * FROM WEB_SERIES ORDER BY RELEASE_YEAR DESC;
DELIMITER //

DROP PROCEDURE IF EXISTS USER_INPUT//

CREATE PROCEDURE USER_INPUT(
    IN USER_ID INT,
    IN NAME VARCHAR(150),
    IN MAIL VARCHAR(255),
    IN PASS VARCHAR(255)
)
BEGIN 
    INSERT INTO USER(USERID, USERNAME, EMAIL, PASSWORD)
    VALUES (USER_ID, NAME, MAIL, PASS);
END//

DELIMITER ;

DELIMITER //
DROP PROCEDURE IF EXISTS GetRecommendationsByGenre; 
CREATE PROCEDURE GetRecommendationsByGenre (
    IN genreName VARCHAR(50)
)
BEGIN
    SELECT 
        WS.series_id,
        WS.series_name,
        WS.release_year,
        WS.rating,
        G.genre_name
    FROM 
        WEB_SERIES WS
    JOIN 
        SERIES_GENRE SG ON WS.series_id = SG.series_id
    JOIN 
        GENRE G ON SG.genre_id = G.genre_id
    WHERE 
        G.genre_name = genreName
    ORDER BY 
        WS.rating DESC;
END //

DELIMITER ;




DELIMITER //
CREATE TRIGGER UpdateExistingRating
BEFORE INSERT ON RATINGS
FOR EACH ROW
BEGIN
    -- Check if the user has already rated the series
    IF EXISTS (
        SELECT 1 FROM RATINGS
        WHERE USERID = NEW.USERID AND SERIES_ID = NEW.SERIES_ID
    ) THEN
        -- If the rating already exists, delete the old rating
        DELETE FROM RATINGS
        WHERE USERID = NEW.USERID AND SERIES_ID = NEW.SERIES_ID;
    END IF;
END //
DELIMITER ;

DELIMITER //
CREATE TRIGGER PreventDuplicateSeries
BEFORE INSERT ON WEB_SERIES
FOR EACH ROW
BEGIN
    IF EXISTS (SELECT 1 FROM WEB_SERIES WHERE LOWER(series_name) = LOWER(NEW.series_name)) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'A series with this name already exists';
    END IF;
END //
DELIMITER ;


alter table user
rename column passwordhash to password;

INSERT INTO WEB_SERIES (series_id, series_name, release_year, ratings)
VALUES
    (1, 'Breaking Bad', 2008, 4.9),
    (2, 'Game of Thrones', 2011, 4.8),
    (3, 'Stranger Things', 2016, 4.7),
    (4, 'The Crown', 2016, 4.5),
    (5, 'The Mandalorian', 2019, 4.6),
    (6, 'Sherlock', 2010, 4.8),
    (7, 'Dark', 2017, 4.7),
    (8, 'The Witcher', 2019, 4.3),
    (9, 'Friends', 1994, 4.6),
    (10, 'The Office', 2005, 4.7),
    (11, 'Black Mirror', 2011, 4.4),
    (12, 'Narcos', 2015, 4.5),
    (13, 'Money Heist', 2017, 4.6),
    (14, 'The Boys', 2019, 4.5),
    (15, 'Parks and Recreation', 2009, 4.4),
    (16, 'Westworld', 2016, 4.2),
    (17, 'House of Cards', 2013, 4.3),
    (18, 'BoJack Horseman', 2014, 4.2),
    (19, 'Peaky Blinders', 2013, 4.6),
    (20, 'The Umbrella Academy', 2019, 4.4);
    
    alter table web_series
    rename column ratings to rating;

alter table user
rename column passwordHash to password;

INSERT INTO GENRE (genre_id, genre_name)
VALUES
    (1, 'Drama'),
    (2, 'Comedy'),
    (3, 'Thriller'),
    (4, 'Fantasy'),
    (5, 'Sci-Fi'),
    (6, 'Crime'),
    (7, 'Adventure'),
    (8, 'Horror'),
    (9, 'Romance'),
    (10, 'Mystery');

INSERT INTO SERIES_GENRE (series_id, genre_id)
VALUES
    (1, 1),  -- Breaking Bad: Drama
    (1, 6),  -- Breaking Bad: Crime
    (2, 1),  -- Game of Thrones: Drama
    (2, 4),  -- Game of Thrones: Fantasy
    (3, 5),  -- Stranger Things: Sci-Fi
    (3, 8),  -- Stranger Things: Horror
    (4, 1),  -- The Crown: Drama
    (5, 4),  -- The Mandalorian: Fantasy
    (5, 7),  -- The Mandalorian: Adventure
    (6, 10), -- Sherlock: Mystery
    (6, 6),  -- Sherlock: Crime
    (7, 5),  -- Dark: Sci-Fi
    (7, 10), -- Dark: Mystery
    (8, 4),  -- The Witcher: Fantasy
    (8, 7),  -- The Witcher: Adventure
    (9, 2),  -- Friends: Comedy
    (9, 9),  -- Friends: Romance
    (10, 2), -- The Office: Comedy
    (11, 5), -- Black Mirror: Sci-Fi
    (11, 3), -- Black Mirror: Thriller
    (12, 6), -- Narcos: Crime
    (13, 6), -- Money Heist: Crime
    (14, 3), -- The Boys: Thriller
    (14, 4), -- The Boys: Fantasy
    (15, 2), -- Parks and Recreation: Comedy
    (16, 5), -- Westworld: Sci-Fi
    (16, 3), -- Westworld: Thriller
    (17, 1), -- House of Cards: Drama
    (18, 2), -- BoJack Horseman: Comedy
    (18, 1), -- BoJack Horseman: Drama
    (19, 6), -- Peaky Blinders: Crime
    (19, 1), -- Peaky Blinders: Drama
    (20, 4), -- The Umbrella Academy: Fantasy
    (20, 5); -- The Umbrella Academy: Sci-Fi

DELIMITER //
CREATE TRIGGER UpdateSeriesRatingAfterInsert
AFTER INSERT ON RATINGS
FOR EACH ROW
BEGIN
    DECLARE currentRating FLOAT;
    DECLARE totalRatings INT;

    SELECT AVG(RATINGS), COUNT(RATINGS)
    INTO currentRating, totalRatings
    FROM RATINGS
    WHERE SERIES_ID = NEW.SERIES_ID;

    UPDATE WEB_SERIES
    SET RATING = currentRating
    WHERE SERIES_ID = NEW.SERIES_ID;
END //
DELIMITER ;

INSERT INTO ratings (USERID, SERIES_ID,RATINGS)
VALUES
    (1, 1, 4.9),
    (1, 2, 4.8),
    (1, 3, 4.7),
    (1, 4, 4.5),
    (1, 5, 4.6),
    (1, 6, 4.8),
    (1, 7, 4.7),
    (1, 8, 4.3),
    (1, 9, 4.6),
    (1, 10, 4.7),
    (1, 11, 4.4),
    (1, 12, 4.5),
    (1, 13, 4.6),
    (1, 14, 4.5),
    (1, 15, 4.4),
    (1, 16, 4.2),
    (1, 17, 4.3),
    (1, 18, 4.2),
    (1, 19, 4.6),
    (1, 20, 4.4);
