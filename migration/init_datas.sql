-- Données pour les types d'espace (selon le sujet)
INSERT OR IGNORE INTO espace_type (name) VALUES 
('Salle de réunion'),
('Bureau temporaire'),
('Espace événementiel');

-- Données pour les status de réservation (classique)
INSERT OR IGNORE INTO reservation_status (status) VALUES 
('En attente'),
('Confirmée'),
('Annulée'),
('Terminée');

-- Données pour les types de paiement
INSERT OR IGNORE INTO payment_type (type) VALUES 
('Carte Bancaire'),
('Virement'),
('Espèces'),
('PayPal');

-- Données clients (10 clients variés)
INSERT OR IGNORE INTO client (name, surname, email, phone, address) VALUES 
('Dupont', 'Jean', 'jean.dupont@example.com', '0601010101', '10 Rue de la Paix, Paris'),
('Martin', 'Sophie', 'sophie.martin@example.com', '0602020202', '5 Avenue Victor Hugo, Lyon'),
('Bernard', 'Lucas', 'lucas.bernard@example.com', '0603030303', '12 Place du Capitole, Toulouse'),
('Dubois', 'Emma', 'emma.dubois@example.com', '0604040404', '8 Rue Royale, Lille'),
('Thomas', 'Hugo', 'hugo.thomas@example.com', '0605050505', '3 Boulevard Carnot, Nice'),
('Robert', 'Chloé', 'chloe.robert@example.com', '0606060606', '45 Quai des Chartrons, Bordeaux'),
('Richard', 'Gabriel', 'gabriel.richard@example.com', '0607070707', '22 Rue Jeanne d''Arc, Rouen'),
('Petit', 'Léa', 'lea.petit@example.com', '0608080808', '7 Grand Rue, Strasbourg'),
('Durand', 'Arthur', 'arthur.durand@example.com', '0609090909', '15 Cours Mirabeau, Aix-en-Provence'),
('Leroy', 'Manon', 'manon.leroy@example.com', '0610101010', '9 Rue de la République, Marseille');

-- Données espaces (Mélange des 3 types)
INSERT OR IGNORE INTO espace (name, description, capacity, location, available, espace_type_id) VALUES 
('Salle Alpha', 'Grande salle de réunion avec projecteur 4K', 12, 'Etage 1 - Aile Nord', TRUE, 1),
('Salle Bêta', 'Petite salle de réunion cosy', 4, 'Etage 1 - Aile Sud', TRUE, 1),
('Bureau 101', 'Bureau individuel calme', 1, 'Etage 2', TRUE, 2),
('Bureau 102', 'Bureau double avec vue', 2, 'Etage 2', FALSE, 2),
('L''Atrium', 'Grand espace pour cocktails et présentations', 50, 'Rez-de-chaussée', TRUE, 3),
('Le Loft', 'Espace créatif et modulable', 20, 'Dernier étage', TRUE, 3),
('Salle Gamma', 'Salle de visioconférence équipée', 6, 'Etage 1 - Centre', TRUE, 1),
('Bureau 103', 'Bureau open-space partagé', 1, 'Etage 2', TRUE, 2),
('L''Auditorium', 'Salle de conférence avec scène', 100, 'Sous-sol', TRUE, 3),
('Bureau 104', 'Bureau de direction temporaire', 1, 'Etage 3', TRUE, 2);

-- Données réservations (Mix de dates passées et futures, statuts de paiement et types)
INSERT OR IGNORE INTO reservation (timestamp_start, timestamp_end, status_payment, size_group, client_id, espace_id, payment_type_id) VALUES 
-- Réservations passées
('2023-10-01 09:00:00', '2023-10-01 12:00:00', TRUE, 10, 1, 1, 1),
('2023-10-02 14:00:00', '2023-10-02 18:00:00', TRUE, 3, 2, 2, 2),
('2023-10-05 08:00:00', '2023-10-05 18:00:00', TRUE, 1, 3, 3, 1),
('2023-10-10 10:00:00', '2023-10-10 11:00:00', TRUE, 2, 4, 4, 3),
('2023-11-01 19:00:00', '2023-11-01 23:00:00', TRUE, 45, 5, 5, 2),

-- Réservations récentes / en cours
('2024-01-15 09:00:00', '2024-01-16 18:00:00', TRUE, 15, 6, 6, 1),
('2024-02-01 10:00:00', '2024-02-01 12:00:00', FALSE, 5, 7, 7, NULL),
('2024-02-10 09:00:00', '2024-02-10 17:00:00', TRUE, 1, 8, 8, 4),
('2024-02-14 18:00:00', '2024-02-14 22:00:00', FALSE, 80, 9, 9, NULL),
('2024-02-20 08:00:00', '2024-02-20 12:00:00', TRUE, 1, 10, 10, 1),

-- Réservations futures
('2025-05-01 09:00:00', '2025-05-01 17:00:00', FALSE, 12, 1, 1, NULL),
('2025-06-10 14:00:00', '2025-06-10 16:00:00', TRUE, 4, 2, 2, 1),
('2025-07-01 09:00:00', '2025-07-31 18:00:00', FALSE, 1, 3, 3, NULL),
('2025-08-15 10:00:00', '2025-08-15 18:00:00', TRUE, 30, 5, 5, 2),
('2025-09-01 08:00:00', '2025-09-01 10:00:00', TRUE, 1, 4, 8, 3),
('2025-10-05 09:00:00', '2025-10-05 18:00:00', FALSE, 50, 6, 9, NULL),
('2025-11-20 13:00:00', '2025-11-20 15:00:00', TRUE, 6, 7, 7, 1),
('2025-12-01 09:00:00', '2025-12-01 12:00:00', FALSE, 2, 8, 4, NULL),
('2026-01-10 10:00:00', '2026-01-10 16:00:00', TRUE, 1, 9, 10, 4),
('2026-02-14 19:00:00', '2026-02-14 23:30:00', FALSE, 25, 10, 6, NULL);
