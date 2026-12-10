
from datetime import date
from typing import Optional
from pydantic import BaseModel


class ShipmentCreate(BaseModel):
    shipment_id: str
    origin: Optional[str] = None
    destination: Optional[str] = None
    shipping_mode: Optional[str] = None
    distance_km: Optional[float] = None
    supplier_id: Optional[str] = None
    carrier: Optional[str] = None
    order_date: Optional[date] = None
    planned_delivery_date: Optional[date] = None
    actual_delivery_date: Optional[date] = None
    quantity: Optional[int] = None
    order_value: Optional[float] = None
    delay_days: Optional[int] = None
    status: Optional[str] = None
