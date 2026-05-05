from elasticsearch import AsyncElasticsearch

class ElasticConnection:
    def __init__(self, host: str, port: int, username: str = None, password: str = None):
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.client = None

    async def connect(self):
        try:
            # The 'scheme' key is mandatory in newer elasticsearch-py versions
            host_config = {
                "host": self.host, 
                "port": self.port, 
                "scheme": "http" 
            }

            if self.username and self.password:
                self.client = AsyncElasticsearch(
                    hosts=[host_config],
                    basic_auth=(self.username, self.password) # 'http_auth' is deprecated in 8.x
                )
            else:
                self.client = AsyncElasticsearch(
                    hosts=[host_config]
                )
                
            # Test the connection
            if await self.client.ping():
                print("Connected to Elasticsearch")
            else:
                raise Exception("Elasticsearch ping failed")
                
        except Exception as e:
            print(f"Error connecting to Elasticsearch: {e}")
            raise

    async def disconnect(self):
        if self.client:
            await self.client.close()
            print("Disconnected from Elasticsearch")