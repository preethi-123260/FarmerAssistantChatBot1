CREATE DATABASE farmer_assistant;
use farmer_assistant;
CREATE TABLE crops (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Crop_name VARCHAR(50),
    Season VARCHAR(100),
    Soil_type VARCHAR(100),
    Temperature VARCHAR(50),
    SeedRate VARCHAR(100),
    Irrigation TEXT,
    Fertilizer TEXT,
    Harvest_time VARCHAR(100),
    Yield_info VARCHAR(100)
);
INSERT INTO crops
(Crop_name, Season, Soil_type, Temperature,
 SeedRate, Irrigation, Fertilizer,
 Harvest_time, Yield_info)

VALUES

('Paddy',
 'Kharif (June-Oct)',
 'Clay and Loamy Soil',
 '20-35°C',
 '20-25 kg/acre',
 'Standing Water',
 'DAP, Urea, Potash',
 '120-150 Days',
 '25-35 Quintals/Acre'),

('Maize',
 'Kharif & Rabi',
 'Loamy Soil',
 '18-27°C',
 '8-10 kg/acre',
 'Moderate Irrigation',
 'NPK Fertilizer',
 '90-120 Days',
 '30-40 Quintals/Acre'),

('Cotton',
 'Kharif',
 'Black Soil',
 '21-30°C',
 '1.5 kg/acre',
 'Regular Irrigation',
 'Organic Manure',
 '150-180 Days',
 '15-20 Quintals/Acre'),
 (
'Tomato',
'Rabi and Summer',
'Well-drained Loamy Soil',
'20-30°C',
'NPK, Farmyard Manure',
'Every 5-7 days',
'90-120 days',
'200-300 quintals/acre'
);
 CREATE TABLE pests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Crop_name VARCHAR(50),
    pest_name VARCHAR(100),
    symptoms TEXT,
    control_method TEXT
);
INSERT INTO pests
(Crop_name,pest_name,symptoms,control_method)

VALUES

('Paddy',
 'Brown Plant Hopper',
 'Leaves become yellow',
 'Spray Imidacloprid'),

('Paddy',
 'Stem Borer',
 'Dead Heart Symptoms',
 'Use Chlorantraniliprole'),

('Maize',
 'Fall Armyworm',
 'Holes in leaves',
 'Apply Spinosad'),

('Cotton',
 'Pink Bollworm',
 'Damaged cotton bolls',
 'Use pheromone traps');
 CREATE TABLE market_prices (

id INT AUTO_INCREMENT PRIMARY KEY,

Crop_name VARCHAR(50),

market_name VARCHAR(100),

price DECIMAL(10,2),

updated_date DATE

);
INSERT INTO market_prices
(Crop_name,market_name,price,updated_date)

VALUES

('Paddy','Bangalore',2400,'2026-06-22'),
('Paddy','Chennai',2450,'2026-06-22'),
('Maize','Bangalore',2200,'2026-06-22'),
('Cotton','Hyderabad',7200,'2026-06-22');
CREATE TABLE contacts(

id INT AUTO_INCREMENT PRIMARY KEY,

name VARCHAR(100),

email VARCHAR(100),

message TEXT

);
select * from crops;