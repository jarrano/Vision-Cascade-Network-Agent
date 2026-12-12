# Step 1: Define the IR Schema (Pydantic)
# First, let's create the exact "contract" (Pydantic model) that your Agent will pass to diagram_generator.py. Create a file called models.py:

from pydantic import BaseModel, Field
from typing import List, Optional

class Device(BaseModel):
    id: str = Field(..., description="Unique ID, e.g., SW1")
    label: str = Field(..., description="Text to display, e.g., Core Switch")
    vendor: Optional[str] = None
    shape: str = "box"  # box, ellipse, cylinder
    color: str = "lightblue"

class Link(BaseModel):
    source: str
    target: str
    label: Optional[str] = None
    style: str = "solid" # solid or dashed

class NetworkIR(BaseModel):
    title: str
    devices: List[Device]
    links: List[Link]