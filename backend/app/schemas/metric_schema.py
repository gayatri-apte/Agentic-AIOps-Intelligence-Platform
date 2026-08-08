from datetime import datetime
from pydantic import BaseModel, ConfigDict


class MetricResponse(BaseModel):

    id: int

    timestamp: datetime

    server_name: str

    manufacturer: str

    model: str

    health: str

    cpu_count: int

    logical_processors: int

    memory_gb: float

    cpu1_temp_c: float

    intake_temp_c: float

    fan1_rpm: int

    fan2_rpm: int

    power_consumed_watts: float

    average_power_watts: float

    max_power_watts: float

    min_power_watts: float

    power_allocated_watts: float

    power_state: str

    model_config = ConfigDict(from_attributes=True) # It allows reading data from object attributes (commonly used in SQLAlchemy ORM objects).
    