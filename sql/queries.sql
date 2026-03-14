
-- Successful bookings
SELECT * FROM ola_rides WHERE Booking_Status='Success';

-- Average ride distance by vehicle
SELECT Vehicle_Type, AVG(Ride_Distance) AS Avg_Distance
FROM ola_rides
GROUP BY Vehicle_Type;

-- Cancelled rides
SELECT COUNT(*) AS Cancelled_Rides
FROM ola_rides
WHERE Booking_Status='Cancelled';

-- Top 5 customers
SELECT Customer_ID, COUNT(*) AS Total_Rides
FROM ola_rides
GROUP BY Customer_ID
ORDER BY Total_Rides DESC
LIMIT 5;

-- Revenue by payment method
SELECT Payment_Method, SUM(Booking_Value) AS Revenue
FROM ola_rides
GROUP BY Payment_Method;
