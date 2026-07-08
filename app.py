import database_handler

DATABASE = database_handler.Class()



try:
	assert DATABASE.is_connected
	print("main function")

except Exception as error:
	print(error)

finally:
	DATABASE.disconnect()