import os
from neo4j import GraphDatabase
import logging

logger = logging.getLogger(__name__)

class Neo4jClient:
    def __init__(self):
        self.uri = os.environ.get('NEO4J_URI', 'bolt://localhost:7687')
        self.username = os.environ.get('NEO4J_USERNAME', 'neo4j')
        self.password = os.environ.get('NEO4J_PASSWORD', 'password')
        self.driver = None
        self.connect()

    def connect(self):
        try:
            self.driver = GraphDatabase.driver(self.uri, auth=(self.username, self.password))
            self.driver.verify_connectivity()
            logger.info("Connected to Neo4j successfully")
        except Exception as e:
            logger.error(f"Failed to connect to Neo4j: {e}")
            self.driver = None

    def close(self):
        if self.driver:
            self.driver.close()

    def run_query(self, query, parameters=None):
        if not self.driver:
            logger.error("Neo4j driver not connected")
            return None
        
        try:
            with self.driver.session() as session:
                result = session.run(query, parameters or {})
                return [record.data() for record in result]
        except Exception as e:
            logger.error(f"Error running Neo4j query: {e}")
            return None

    def create_document_node(self, document_id, filename, file_type, upload_date):
        query = """
        CREATE (d:Document {
            id: $document_id,
            filename: $filename,
            file_type: $file_type,
            upload_date: $upload_date,
            status: 'processed'
        })
        RETURN d
        """
        parameters = {
            'document_id': document_id,
            'filename': filename,
            'file_type': file_type,
            'upload_date': upload_date
        }
        return self.run_query(query, parameters)

    def create_chunk_node(self, chunk_id, document_id, content, chunk_index):
        query = """
        MATCH (d:Document {id: $document_id})
        CREATE (c:Chunk {
            id: $chunk_id,
            content: $content,
            chunk_index: $chunk_index
        })
        CREATE (d)-[:HAS_CHUNK]->(c)
        RETURN c
        """
        parameters = {
            'chunk_id': chunk_id,
            'document_id': document_id,
            'content': content,
            'chunk_index': chunk_index
        }
        return self.run_query(query, parameters)

    def create_entity_node(self, entity_type, entity_id, properties):
        # Create entity node with dynamic properties
        props_str = ', '.join([f"{k}: ${k}" for k in properties.keys()])
        query = f"""
        CREATE (e:{entity_type} {{
            id: $entity_id,
            {props_str}
        }})
        RETURN e
        """
        parameters = {'entity_id': entity_id, **properties}
        return self.run_query(query, parameters)

    def create_relationship(self, from_id, to_id, relationship_type, from_label=None, to_label=None):
        # If labels are not provided, match by id only
        from_match = f"(from:{from_label} {{id: $from_id}})" if from_label else "(from {id: $from_id})"
        to_match = f"(to:{to_label} {{id: $to_id}})" if to_label else "(to {id: $to_id})"
        
        query = f"""
        MATCH {from_match}
        MATCH {to_match}
        CREATE (from)-[:{relationship_type}]->(to)
        """
        parameters = {'from_id': from_id, 'to_id': to_id}
        return self.run_query(query, parameters)

    def search_entities(self, search_term, entity_types=None):
        if entity_types:
            type_filter = f"WHERE n:{' OR n:'.join(entity_types)}"
        else:
            type_filter = ""
        
        query = f"""
        MATCH (n)
        {type_filter}
        WHERE ANY(prop IN keys(n) WHERE toString(n[prop]) CONTAINS $search_term)
        RETURN n, labels(n) as labels
        LIMIT 50
        """
        return self.run_query(query, {'search_term': search_term})

    def get_document_entities(self, document_id):
        query = """
        MATCH (d:Document {id: $document_id})-[:HAS_CHUNK]->(c:Chunk)-[:CONTAINS_ENTITY]->(e)
        RETURN e, labels(e) as labels
        """
        return self.run_query(query, {'document_id': document_id})

    def cypher_to_natural_language(self, cypher_query, results):
        # Simple conversion - in production, you'd use an LLM for this
        if not results:
            return "No results found for your query."
        
        if len(results) == 1:
            return f"Found 1 result: {results[0]}"
        else:
            return f"Found {len(results)} results. Here are the first few: {results[:3]}"

# Global instance
neo4j_client = Neo4jClient()

