from geometry.points import Point
from pydantic import BaseModel

class Line(BaseModel):
    type: str = "line"

    start: Point
    end: Point

    layer: str