-- Jalankan di phpMyAdmin / terminal MySQL (XAMPP / Laragon)
CREATE DATABASE IF NOT EXISTS db_kos;
USE db_kos;

DROP TABLE IF EXISTS pembayaran;
DROP TABLE IF EXISTS sewa;
DROP TABLE IF EXISTS kamar;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id_user        VARCHAR(20) PRIMARY KEY,
    nama           VARCHAR(100) NOT NULL,
    username       VARCHAR(50)  NOT NULL UNIQUE,
    password       CHAR(64)     NOT NULL,          -- SHA-256 hex
    role           ENUM('admin','pemilik','penyewa') NOT NULL,
    kode_admin     VARCHAR(20)  NULL,
    no_rekening    VARCHAR(30)  NULL,
    nama_bank      VARCHAR(50)  NULL,
    kontak_darurat VARCHAR(30)  NULL,
    pekerjaan      VARCHAR(50)  NULL
);

CREATE TABLE kamar (
    id_kamar        VARCHAR(20) PRIMARY KEY,
    nomor_kamar     VARCHAR(10)   NOT NULL,
    harga           DECIMAL(12,2) NOT NULL,
    status_tersedia TINYINT(1)    NOT NULL DEFAULT 1,
    id_pemilik      VARCHAR(20)   NOT NULL,
    FOREIGN KEY (id_pemilik) REFERENCES users(id_user)
);

CREATE TABLE sewa (
    id_sewa     VARCHAR(20) PRIMARY KEY,
    id_penyewa  VARCHAR(20) NOT NULL,
    id_kamar    VARCHAR(20) NOT NULL,
    tgl_mulai   DATE        NOT NULL,
    durasi      INT         NOT NULL,              -- bulan
    status      VARCHAR(20) NOT NULL DEFAULT 'diajukan',
    FOREIGN KEY (id_penyewa) REFERENCES users(id_user),
    FOREIGN KEY (id_kamar)   REFERENCES kamar(id_kamar)
);

CREATE TABLE pembayaran (
    id_pembayaran     VARCHAR(20) PRIMARY KEY,
    id_sewa           VARCHAR(20)   NOT NULL,
    tgl_bayar         DATE          NULL,
    jumlah            DECIMAL(12,2) NOT NULL,
    status_verifikasi TINYINT(1)    NULL,          -- NULL=menunggu, 1=valid, 0=ditolak
    FOREIGN KEY (id_sewa) REFERENCES sewa(id_sewa)
);

-- Data awal (password: admin123 / pemilik123 / penyewa123)
INSERT INTO users (id_user, nama, username, password, role, kode_admin) VALUES
 ('U001','Administrator','admin',SHA2('admin123',256),'admin','ADM-01');
INSERT INTO users (id_user, nama, username, password, role, no_rekening, nama_bank) VALUES
 ('U002','Bu Sari','pemilik',SHA2('pemilik123',256),'pemilik','1234567890','BRI');
INSERT INTO users (id_user, nama, username, password, role, kontak_darurat, pekerjaan) VALUES
 ('U003','Andi Pratama','penyewa',SHA2('penyewa123',256),'penyewa','081234567890','Mahasiswa');

INSERT INTO kamar (id_kamar, nomor_kamar, harga, status_tersedia, id_pemilik) VALUES
 ('K01','101',750000,1,'U002'),
 ('K02','102',850000,1,'U002'),
 ('K03','201',1000000,1,'U002');
