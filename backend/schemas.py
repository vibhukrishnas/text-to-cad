from pydantic import BaseModel
from typing import List, Optional, Tuple, Literal, Union

class BaseComponent(BaseModel):
    id: str
    type: str

class PipeComponent(BaseComponent):
    type: Literal["pipe"]
    start: Tuple[float, float, float]
    end: Tuple[float, float, float]
    diameter: float
    material: str = "Carbon Steel"

class ValveComponent(BaseComponent):
    type: Literal["valve"]
    position: Tuple[float, float, float]
    valve_type: str = "gate"

class TankComponent(BaseComponent):
    type: Literal["tank"]
    center: Tuple[float, float, float]
    radius: float
    height: float

class DesignResponse(BaseModel):
    components: List[Union[PipeComponent, ValveComponent, TankComponent]]
