import re
import json
import logging
from typing import List, Dict, Any
import spacy
from transformers import pipeline

logger = logging.getLogger(__name__)

class AIProcessor:
    def __init__(self):
        self.nlp = None
        self.qa_pipeline = None
        self.ner_pipeline = None
        self.initialize_models()

    def initialize_models(self):
        try:
            # Load spaCy model for NER (download with: python -m spacy download en_core_web_sm)
            # For now, we'll use a simple approach without requiring model downloads
            logger.info("AI Processor initialized (using simple text processing)")
        except Exception as e:
            logger.error(f"Error initializing AI models: {e}")

    def extract_entities_simple(self, text: str, chunk_id: str) -> List[Dict[str, Any]]:
        """
        Simple entity extraction using regex patterns.
        In production, you'd use more sophisticated NLP models.
        """
        entities = []
        
        # Extract email addresses
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        for email in emails:
            entities.append({
                'type': 'Email',
                'value': email,
                'chunk_id': chunk_id,
                'confidence': 0.9
            })

        # Extract phone numbers (simple pattern)
        phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
        phones = re.findall(phone_pattern, text)
        for phone in phones:
            entities.append({
                'type': 'Phone',
                'value': phone,
                'chunk_id': chunk_id,
                'confidence': 0.8
            })

        # Extract dates (simple pattern)
        date_pattern = r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b'
        dates = re.findall(date_pattern, text)
        for date in dates:
            entities.append({
                'type': 'Date',
                'value': date,
                'chunk_id': chunk_id,
                'confidence': 0.7
            })

        # Extract capitalized words as potential names/organizations
        name_pattern = r'\b[A-Z][a-z]+ [A-Z][a-z]+\b'
        names = re.findall(name_pattern, text)
        for name in names:
            entities.append({
                'type': 'Person',
                'value': name,
                'chunk_id': chunk_id,
                'confidence': 0.6
            })

        return entities

    def extract_relationships_simple(self, entities: List[Dict[str, Any]], text: str) -> List[Dict[str, Any]]:
        """
        Simple relationship extraction based on proximity and patterns.
        """
        relationships = []
        
        # Simple rule: if a person and organization appear in the same chunk, create a relationship
        persons = [e for e in entities if e['type'] == 'Person']
        orgs = [e for e in entities if e['type'] == 'Organization']
        
        for person in persons:
            for org in orgs:
                if person['chunk_id'] == org['chunk_id']:
                    relationships.append({
                        'from': person['value'],
                        'to': org['value'],
                        'type': 'WORKS_AT',
                        'confidence': 0.5
                    })

        return relationships

    def process_document_chunks(self, chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Process document chunks to extract entities and relationships.
        """
        all_entities = []
        all_relationships = []

        for chunk in chunks:
            # Extract entities from chunk
            entities = self.extract_entities_simple(chunk['content'], chunk['chunk_id'])
            all_entities.extend(entities)

            # Extract relationships within chunk
            relationships = self.extract_relationships_simple(entities, chunk['content'])
            all_relationships.extend(relationships)

        return {
            'entities': all_entities,
            'relationships': all_relationships
        }

    def generate_cypher_query(self, question: str) -> str:
        """
        Simple question to Cypher conversion.
        In production, you'd use a fine-tuned LLM for this.
        """
        question_lower = question.lower()
        
        # Simple pattern matching for common questions
        if 'how many' in question_lower:
            if 'person' in question_lower or 'people' in question_lower:
                return "MATCH (p:Person) RETURN count(p) as count"
            elif 'document' in question_lower:
                return "MATCH (d:Document) RETURN count(d) as count"
            elif 'chunk' in question_lower:
                return "MATCH (c:Chunk) RETURN count(c) as count"
        
        elif 'who' in question_lower:
            return "MATCH (p:Person) RETURN p.value as name LIMIT 10"
        
        elif 'what' in question_lower and 'skill' in question_lower:
            return "MATCH (s:Skill) RETURN s.value as skill LIMIT 10"
        
        elif 'find' in question_lower or 'search' in question_lower:
            # Extract search terms (simple approach)
            words = question_lower.split()
            search_terms = [w for w in words if len(w) > 3 and w not in ['find', 'search', 'for', 'the', 'and', 'or']]
            if search_terms:
                search_term = search_terms[0]
                return f"MATCH (n) WHERE ANY(prop IN keys(n) WHERE toString(n[prop]) CONTAINS '{search_term}') RETURN n LIMIT 10"
        
        # Default query
        return "MATCH (n) RETURN n LIMIT 5"

    def answer_question(self, question: str, cypher_results: List[Dict[str, Any]]) -> str:
        """
        Convert Cypher results to natural language answer.
        """
        if not cypher_results:
            return "I couldn't find any relevant information to answer your question."

        question_lower = question.lower()
        
        if 'how many' in question_lower:
            if cypher_results and 'count' in cypher_results[0]:
                count = cypher_results[0]['count']
                return f"I found {count} items matching your query."
        
        elif 'who' in question_lower:
            names = [result.get('name', str(result)) for result in cypher_results[:5]]
            if names:
                return f"Here are some people I found: {', '.join(names)}"
        
        elif 'what' in question_lower and 'skill' in question_lower:
            skills = [result.get('skill', str(result)) for result in cypher_results[:5]]
            if skills:
                return f"Here are some skills I found: {', '.join(skills)}"
        
        # Default response
        return f"I found {len(cypher_results)} results. Here's a summary: {str(cypher_results[:3])}"

# Global instance
ai_processor = AIProcessor()

