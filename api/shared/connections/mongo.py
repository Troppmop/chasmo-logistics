from pymongo import MongoClient

class MongoDBConnection:
    def __init__(self, uri: str, database_name: str):
        self.uri = uri
        self.database_name = database_name
        self.client = None
        self.db = None

    def connect(self):
        self.client = MongoClient(self.uri)
        self.db = self.client[self.database_name]

    def disconnect(self):
        if self.client:
            self.client.close()
            self.client = None
            self.db = None