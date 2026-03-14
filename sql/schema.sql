
CREATE DATABASE IF NOT EXISTS ola_database;
USE ola_database;

CREATE TABLE IF NOT EXISTS ola_rides (
    Booking_ID INT,
    Vehicle_Type VARCHAR(50),
    Ride_Distance FLOAT,
    Booking_Value FLOAT,
    Booking_Status VARCHAR(50),
    Customer_ID INT,
    Payment_Method VARCHAR(50),
    Driver_Rating FLOAT,
    Customer_Rating FLOAT
);
