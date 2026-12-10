
from fastapi import FastAPI, HTTPException
from psycopg2.extras import RealDictCursor

from database import get_db_connection
from models import ShipmentCreate

app = FastAPI(
    title="SupplyPrescript API",
    description="Shipment Delay Prediction and Prescriptive Analytics",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "SupplyPrescript API is running",
        "status": "success"
    }


@app.get("/health")
def health_check():
    connection = None

    try:
        connection = get_db_connection()
        return {
            "status": "healthy",
            "database": "connected"
        }
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )
    finally:
        if connection:
            connection.close()


@app.get("/shipments")
def get_shipments():
    connection = None

    try:
        connection = get_db_connection()

        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                "SELECT * FROM shipments ORDER BY shipment_id"
            )
            shipments = cursor.fetchall()

        return shipments

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve shipments"
        )
    finally:
        if connection:
            connection.close()


@app.post("/shipments", status_code=201)
def create_shipment(shipment: ShipmentCreate):
    connection = None

    try:
        connection = get_db_connection()

        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                INSERT INTO shipments (
                    shipment_id,
                    origin,
                    destination,
                    shipping_mode,
                    distance_km,
                    supplier_id,
                    carrier,
                    order_date,
                    planned_delivery_date,
                    actual_delivery_date,
                    quantity,
                    order_value,
                    delay_days,
                    status
                )
                VALUES (
                    %(shipment_id)s,
                    %(origin)s,
                    %(destination)s,
                    %(shipping_mode)s,
                    %(distance_km)s,
                    %(supplier_id)s,
                    %(carrier)s,
                    %(order_date)s,
                    %(planned_delivery_date)s,
                    %(actual_delivery_date)s,
                    %(quantity)s,
                    %(order_value)s,
                    %(delay_days)s,
                    %(status)s
                )
                RETURNING *
                """,
                shipment.model_dump()
            )

            new_shipment = cursor.fetchone()

        connection.commit()
        return new_shipment

    except Exception as error:
        if connection:
            connection.rollback()

        if getattr(error, "pgcode", None) == "23505":
            raise HTTPException(
                status_code=409,
                detail="Shipment ID already exists"
            )

        raise HTTPException(
            status_code=400,
            detail="Unable to create shipment. Check the supplied data."
        )

    finally:
        if connection:
            connection.close()
