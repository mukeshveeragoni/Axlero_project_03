CREATE TABLE IF NOT EXISTS shipments (
    shipment_id VARCHAR(50) PRIMARY KEY,
    origin VARCHAR(100),
    destination VARCHAR(100),
    shipping_mode VARCHAR(50),
    distance_km NUMERIC(10,2),
    supplier_id VARCHAR(50),
    carrier VARCHAR(100),
    order_date DATE,
    planned_delivery_date DATE,
    actual_delivery_date DATE,
    quantity INTEGER,
    order_value NUMERIC(12,2),
    delay_days INTEGER,
    status VARCHAR(30)
);
