CREATE TABLE production_status (
id SERIAL PRIMARY KEY,
station VARCHAR(50),
status VARCHAR(50)
);

INSERT INTO production_status (station, status) VALUES
('A','Running'),
('B','Stopped');
