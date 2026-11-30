-- OPTIONAL: the app creates this automatically when it starts.
-- Run this in MySQL Workbench only if you want to create it by hand.
CREATE DATABASE IF NOT EXISTS airviz;
USE airviz;
CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(100) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  role VARCHAR(10) NOT NULL DEFAULT 'user',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
