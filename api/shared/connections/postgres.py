from psycopg2 import connect

class PostgresConnection:
    def __init__(self, host, port, database, user, password):
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password

    def connect(self):
        try:
            connection = connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password
            )
            return connection
        except Exception as e:
            print(f"Error connecting to PostgreSQL: {e}")
            return None
    
    def close(self, connection):
        if connection:
            connection.close()
    
    def initialize(self,connection):
        # Here you would add logic to create tables if they don't exist
        connection.cursor().execute("""
       CREATE TABLE IF NOT EXISTS personnel (
    -- Using the 'id' (Personal ID/Mispar Ishi) as the Primary Key
    id VARCHAR(20) PRIMARY KEY, 
    
    rank VARCHAR(50) NOT NULL,
    specialization VARCHAR(100) NOT NULL,
    unit VARCHAR(100) NOT NULL,
    clearance_level VARCHAR(50) NOT NULL,
    current_status VARCHAR(50) NOT NULL,
    
    -- Metadata for tracking updates (Crucial for Kafka syncing)
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);""")
        connection.commit()
