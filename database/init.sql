CREATE TABLE IF NOT EXISTS ambulances (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    status TEXT NOT NULL,
    lat DOUBLE PRECISION,
    lon DOUBLE PRECISION,
    updated_at TIMESTAMP DEFAULT now()
);

-- fictional demo data (Tunis)
INSERT INTO ambulances (name, status, lat, lon) VALUES
    ('AMB-001', 'available',   36.8065, 10.1815),
    ('AMB-002', 'on_mission',  36.8190, 10.1658),
    ('AMB-003', 'maintenance', 36.8400, 10.2300);