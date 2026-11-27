-- Late Delivery Mystery: create the table for the cleaned data
-- Load data/clean/orders_clean.csv into it with pgAdmin Import/Export Data

CREATE TABLE orders_clean (
    order_id          VARCHAR(10) PRIMARY KEY,
    order_date        DATE,
    order_time        TIME,
    restaurant_type   VARCHAR(30),
    area              VARCHAR(30),
    distance_km       NUMERIC(5,1),
    weather           VARCHAR(15),
    rider_rating      NUMERIC(2,1),
    prep_time_min     INT,
    promised_time_min INT,
    delivery_time_min INT,
    order_value       NUMERIC(8,2),
    customer_rating   NUMERIC(2,1),
    delay_min         INT,
    delivery_status   VARCHAR(10),
    late_flag         INT,
    order_hour        INT
);

-- Check the load: should return 1487
SELECT COUNT(*) FROM orders_clean;
