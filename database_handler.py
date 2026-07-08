from os.path import abspath, dirname, join
from models import *
import sqlite3

FOLDER_PATH: str = dirname(abspath(__file__))
DATABASE_PATH: str = join(FOLDER_PATH, "supplies.db")


class Class:
	connection: sqlite3.Connection | None = None
	
	def __init__(self):
		self._connect()
		self._create_tables()

	@property
	def is_connected(self) -> bool:
		return self.connection is not None

	def _connect(self) -> None:
		assert self.connection is None, "Database already connected."
		
		try:
			self.connection = sqlite3.connect(DATABASE_PATH)
			print("[  CONNECT   ]")
		except sqlite3.Error as error:
			self.connection = None
			print(f"Error connecting to database: {error}")
	
	def _create_tables(self) -> None:
		assert self.connection is not None, "No Database connection."

		cursor = self.connection.cursor()
		cursor.execute("PRAGMA foreign_keys = ON;")

		# Shapes
		cursor.execute("""
			CREATE TABLE IF NOT EXISTS shapes (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				name TEXT NOT NULL UNIQUE
			);
		""")

		# Materials
		cursor.execute("""
			CREATE TABLE IF NOT EXISTS materials (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				name TEXT NOT NULL UNIQUE
			);
		""")

		cursor.execute("""
			CREATE TABLE IF NOT EXISTS beads (
				id INTEGER PRIMARY KEY,
				color TEXT,
				size_mm INTEGER NOT NULL,
				image_path TEXT,
				quantity INTEGER DEFAULT 0,
				shape_id INTEGER,
				material_id INTEGER,
				
				FOREIGN KEY (shape_id) REFERENCES shapes(id),
				FOREIGN KEY (material_id) REFERENCES materials(id)
			);
		""")

		self.connection.commit()
		cursor.close()


	def disconnect(self) -> None:
		assert self.connection is not None, "No Database connection."
		
		self.connection.close()
		self.connection = None
		print("[ DISCONNECT ]")