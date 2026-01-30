CREATE INDEX IF NOT EXISTS idx_reservation_period ON reservation(timestamp_start, timestamp_end);
CREATE INDEX IF NOT EXISTS idx_reservation_espace ON reservation(espace_id);
CREATE INDEX IF NOT EXISTS idx_reservation_client ON reservation(client_id);
CREATE INDEX IF NOT EXISTS idx_espace_available_capacity ON espace(available, capacity);
CREATE INDEX IF NOT EXISTS idx_client_name ON client(name, surname);
