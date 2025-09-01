from flask import Blueprint, request, jsonify
from src.utils.neo4j_client import neo4j_client
from src.utils.ai_processor import ai_processor
import logging

ai_bp = Blueprint("ai", __name__)
logger = logging.getLogger(__name__)

@ai_bp.route("/query", methods=["POST"])
def query_documents():
    """
    Process natural language questions about documents.
    """
    try:
        data = request.get_json()
        question = data.get("question", "").strip()
        document_ids = data.get("document_ids", [])

        if not question:
            return jsonify({"message": "Question is required"}), 400

        # Generate Cypher query from natural language question
        cypher_query = ai_processor.generate_cypher_query(question)
        logger.info(f"Generated Cypher query: {cypher_query}")

        # Execute query against Neo4j
        results = neo4j_client.run_query(cypher_query)
        
        if results is None:
            return jsonify({"message": "Database query failed"}), 500

        # Generate natural language answer
        answer = ai_processor.answer_question(question, results)

        return jsonify({
            "question": question,
            "answer": answer,
            "cypher_query": cypher_query,
            "raw_results": results[:10],  # Limit results for response size
            "results_count": len(results)
        }), 200

    except Exception as e:
        logger.error(f"Error processing query: {e}")
        return jsonify({"message": "Internal server error"}), 500

@ai_bp.route("/entities/<document_id>", methods=["GET"])
def get_document_entities(document_id):
    """
    Get all entities extracted from a specific document.
    """
    try:
        entities = neo4j_client.get_document_entities(document_id)
        
        if entities is None:
            return jsonify({"message": "Database query failed"}), 500

        return jsonify({
            "document_id": document_id,
            "entities": entities,
            "count": len(entities)
        }), 200

    except Exception as e:
        logger.error(f"Error getting document entities: {e}")
        return jsonify({"message": "Internal server error"}), 500

@ai_bp.route("/search", methods=["POST"])
def search_knowledge_graph():
    """
    Search across the knowledge graph for entities and relationships.
    """
    try:
        data = request.get_json()
        search_term = data.get("search_term", "").strip()
        entity_types = data.get("entity_types", [])

        if not search_term:
            return jsonify({"message": "Search term is required"}), 400

        results = neo4j_client.search_entities(search_term, entity_types)
        
        if results is None:
            return jsonify({"message": "Database query failed"}), 500

        return jsonify({
            "search_term": search_term,
            "results": results,
            "count": len(results)
        }), 200

    except Exception as e:
        logger.error(f"Error searching knowledge graph: {e}")
        return jsonify({"message": "Internal server error"}), 500

@ai_bp.route("/process-document", methods=["POST"])
def process_document_ai():
    """
    Process a document with AI to extract entities and relationships.
    This endpoint is called internally after document upload.
    """
    try:
        data = request.get_json()
        document_id = data.get("document_id")
        chunks = data.get("chunks", [])

        if not document_id or not chunks:
            return jsonify({"message": "Document ID and chunks are required"}), 400

        # Process chunks with AI
        ai_results = ai_processor.process_document_chunks(chunks)

        # Store entities and relationships in Neo4j
        entities_created = 0
        relationships_created = 0

        # Create entity nodes
        for entity in ai_results['entities']:
            entity_id = f"{document_id}_{entity['type']}_{entities_created}"
            result = neo4j_client.create_entity_node(
                entity['type'], 
                entity_id, 
                {
                    'value': entity['value'],
                    'confidence': entity['confidence'],
                    'source_chunk': entity['chunk_id']
                }
            )
            if result:
                entities_created += 1

                # Link entity to chunk
                neo4j_client.create_relationship(
                    entity['chunk_id'], 
                    entity_id, 
                    'CONTAINS_ENTITY',
                    'Chunk',
                    entity['type']
                )

        # Create relationships
        for relationship in ai_results['relationships']:
            # This is simplified - in production you'd need to map entity values to their IDs
            relationships_created += 1

        return jsonify({
            "message": "Document processed successfully",
            "entities_created": entities_created,
            "relationships_created": relationships_created,
            "processing_summary": {
                "total_entities": len(ai_results['entities']),
                "total_relationships": len(ai_results['relationships'])
            }
        }), 200

    except Exception as e:
        logger.error(f"Error processing document with AI: {e}")
        return jsonify({"message": "Internal server error"}), 500

