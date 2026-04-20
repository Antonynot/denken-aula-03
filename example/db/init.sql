CREATE TABLE IF NOT EXISTS stations (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    board_serial VARCHAR(50) NOT NULL,
    result VARCHAR(10) NOT NULL,
    duration_seconds INT NOT NULL
);

INSERT INTO stations (name, board_serial, result, duration_seconds) VALUES
('MANUFATURA-01', 'MB-AX91-001', 'PASS', 42),
('MANUFATURA-02', 'MB-AX91-002', 'PASS', 39),
('TESTE-01', 'MB-AX91-003', 'FAIL', 51),
('TESTE-01', 'MB-AX91-004', 'PASS', 28);
