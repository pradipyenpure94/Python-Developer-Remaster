"""Multiple inheritance
Logger + Database ---> Application
"""

class Logger:
    """class Logger"""
    def log(self, msg):
        """log method"""
        print(f"[LOG]: {msg}")

class Database:
    """Database class"""
    def connect(self):
        """connect method"""
        print("Database connected..!")

    def save(self, data):
        """save method"""
        print(f"Data saved: {data}")

class Application(Logger, Database):
    """Application class"""
    def application_run(self):
        """Application run method"""
        self.connect()
        self.log(msg="Application started...!")
        self.save(data={"name": "Pradip","designation": "Python developer"})

obj = Application()
obj.application_run()
