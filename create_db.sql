-- Menghapus database jika sudah ada untuk memulai dari awal
DROP DATABASE IF EXISTS campus_events;

-- Membuat database baru
CREATE DATABASE campus_events;

-- Menggunakan database yang baru dibuat
USE campus_events;

-- Membuat tabel 'events'
CREATE TABLE events (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    date DATE NOT NULL,
    location VARCHAR(100) NOT NULL,
    quota INT NOT NULL
);

-- Membuat tabel 'participants'
CREATE TABLE participants (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    event_id INT,
    FOREIGN KEY (event_id) REFERENCES events(id) ON DELETE CASCADE
);

-- Menambahkan data awal ke tabel 'events' untuk pengujian
INSERT INTO events (title, date, location, quota) VALUES
('Workshop Pemrograman Python', '2025-11-10', 'Gedung IT Lt. 3', 50),
('Seminar Keamanan Siber', '2025-11-15', 'Aula Politeknik', 150),
('Lomba Desain UI/UX', '2025-11-20', 'Laboratorium Multimedia', 30);

-- Menambahkan data awal ke tabel 'participants' untuk pengujian
INSERT INTO participants (name, email, event_id) VALUES
('Budi Sentana', 'budi.s@example.com', 1),
('Ani Lestari', 'ani.l@example.com', 1),
('Charlie Darmawan', 'charlie.d@example.com', 2);