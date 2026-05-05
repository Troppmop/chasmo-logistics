from elasticsearch import AsyncElasticsearch
from elasticsearch.exceptions import ElasticsearchException

class ElasticConnection:
    def __init__(self, host: str, port: int, username: str = None, password: str = None):
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.client = None

    async def connect(self):
        try:
            if self.username and self.password:
                self.client = AsyncElasticsearch(
                    hosts=[{"host": self.host, "port": self.port}],
                    http_auth=(self.username, self.password)
                )
            else:
                self.client = AsyncElasticsearch(
                    hosts=[{"host": self.host, "port": self.port}]
                )
            # Test the connection
            await self.client.ping()
            print("Connected to Elasticsearch")
        except ElasticsearchException as e:
            print(f"Error connecting to Elasticsearch: {e}")
            raise

    async def disconnect(self):
        if self.client:
            await self.client.close()
            print("Disconnected from Elasticsearch")