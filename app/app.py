# app/app.py
import reflex as rx
from app.state import State
from app.ui import index

app = rx.App()
app.add_page(index, route="/", title="MediX Assistant")