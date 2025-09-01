from flask import Blueprint, request, jsonify
import os
from werkzeug.utils import secure_filename
from src.utils.document_processor import process_document
from src.utils.neo4j_client import neo4j_client
from src.utils.ai_processor import ai_processor
from src.models.document import Document, DocumentChunk, db
from datetime import datetime
import logging

document_bp = Blueprint("document", __name__)
logger = logging.getLogger(__name__)

UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'uploads')
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'doc', 'docx', 'xls', 'xlsx'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@document_bp.route("/upload", methods=["POST"])
def upload_document():
    if 'file' not in request.files:
        return jsonify({"message": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"message": "No selected file"}), 400
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        if not os.path.exists(UPLOAD_FOLDER):
            os.makedirs(UPLOAD_FOLDER)
        file.save(filepath)

        try:
            # Create document record in database
            document = Document(
                filename=filename,
                original_filename=file.filename,
                file_type=os.path.splitext(filename)[1].lower(),
                file_size=os.path.getsize(filepath),
                processing_status='processing',
                user_id=1  # TODO: Get from current user session
            )
            db.session.add(document)
            db.session.commit()

            # Process the document
            document_id = str(document.id)
            chunks = process_document(filepath, document_id)
            
            # Create document node in Neo4j
            neo4j_client.create_document_node(
                document_id,
                filename,
                document.file_type,
                document.upload_date.isoformat()
            )

            # Store chunks in database and Neo4j
            for i, chunk_data in enumerate(chunks):
                # Store in SQL database
                chunk = DocumentChunk(
                    document_id=document.id,
                    chunk_index=i,
                    content=chunk_data['content'],
                    neo4j_chunk_id=chunk_data['chunk_id']
                )
                db.session.add(chunk)

                # Store in Neo4j
                neo4j_client.create_chunk_node(
                    chunk_data['chunk_id'],
                    document_id,
                    chunk_data['content'],
                    i
                )

            db.session.commit()

            # Process with AI to extract entities and relationships
            try:
                ai_results = ai_processor.process_document_chunks(chunks)
                
                # Store entities in Neo4j
                entities_created = 0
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

                logger.info(f"Created {entities_created} entities for document {document_id}")

            except Exception as e:
                logger.error(f"AI processing failed: {e}")
                # Continue without AI processing

            # Update document status
            document.processing_status = 'completed'
            document.chunks_count = len(chunks)
            document.neo4j_document_id = document_id
            db.session.commit()

            return jsonify({
                "message": "File uploaded and processed successfully", 
                "filename": filename, 
                "document_id": document.id,
                "chunks_count": len(chunks)
            }), 200

        except Exception as e:
            logger.error(f"Error processing document: {e}")
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({"message": f"Error processing file: {str(e)}"}), 500
    
    return jsonify({"message": "File type not allowed"}), 400

@document_bp.route("/documents", methods=["GET"])
def list_documents():
    try:
        # TODO: Filter by current user
        documents = Document.query.all()
        return jsonify({
            "documents": [doc.to_dict() for doc in documents]
        }), 200
    except Exception as e:
        logger.error(f"Error listing documents: {e}")
        return jsonify({"message": "Error retrieving documents"}), 500

@document_bp.route("/documents/<int:document_id>", methods=["GET"])
def get_document(document_id):
    try:
        document = Document.query.get_or_404(document_id)
        chunks = DocumentChunk.query.filter_by(document_id=document_id).all()
        
        return jsonify({
            "document": document.to_dict(),
            "chunks": [chunk.to_dict() for chunk in chunks]
        }), 200
    except Exception as e:
        logger.error(f"Error getting document: {e}")
        return jsonify({"message": "Error retrieving document"}), 500

@document_bp.route("/documents/<int:document_id>", methods=["DELETE"])
def delete_document(document_id):
    try:
        document = Document.query.get_or_404(document_id)
        
        # Delete from filesystem
        filepath = os.path.join(UPLOAD_FOLDER, document.filename)
        if os.path.exists(filepath):
            os.remove(filepath)
        
        # Delete chunks from database
        DocumentChunk.query.filter_by(document_id=document_id).delete()
        
        # Delete document from database
        db.session.delete(document)
        db.session.commit()
        
        # TODO: Delete from Neo4j as well
        
        return jsonify({"message": f"Document deleted successfully"}), 200
    except Exception as e:
        logger.error(f"Error deleting document: {e}")
        return jsonify({"message": "Error deleting document"}), 500

