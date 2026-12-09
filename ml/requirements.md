

\# SupplyPrescript – Member 1 Requirements



\## 1. Project Objective

Develop a machine learning system to predict shipment delivery delays and support better supply chain decisions through prescriptive analytics.



\## 2. Shipment Features



| Feature | Description |

|---|---|

| shipment\_id | Unique shipment identifier |

| origin | Shipment starting location |

| destination | Shipment destination |

| shipping\_mode | Air, road, rail or sea |

| distance\_km | Total transportation distance |

| supplier\_id | Supplier identifier |

| carrier | Transportation company |

| order\_date | Date the order was placed |

| planned\_delivery\_date | Expected delivery date |

| quantity | Number of items shipped |

| order\_value | Total value of shipment |

| weather\_condition | Weather conditions |

| traffic\_level | Traffic conditions |

| supplier\_lead\_time\_days | Supplier preparation time |

| warehouse\_processing\_days | Warehouse processing time |



\## 3. Prediction Targets



\- delay\_days: Difference between actual and planned delivery dates.

\- is\_delayed: 1 if delayed, 0 if delivered on time or early.



\## 4. Machine Learning Objective

Predict shipment delivery delays and support decisions such as:

\- Air freight

\- Secondary supplier

\- Delaying product launch



\## 5. Planned Technologies

\- Python

\- Pandas and NumPy

\- Matplotlib and Seaborn

\- XGBoost

\- SciPy



