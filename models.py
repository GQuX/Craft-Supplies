from dataclasses import dataclass

@dataclass
class Box:
	id: int

@dataclass
class Shape:
	id: int
	name: str

@dataclass
class Material:
	id: int
	name: str

@dataclass
class Bead:
	id: int | None # New entries before insert
	color: str     # Hex like #FFFFFF
	size_mm: int
	image_path: str
	quantity: int
	
	shape_id: int
	material_id: int