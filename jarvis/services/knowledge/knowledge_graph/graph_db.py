"""
🕸️ JARVIS Knowledge Graph System
Store and reason about entities, relationships, and facts
"""

import os
from typing import List, Dict, Optional, Any, Tuple
from dataclasses import dataclass
from enum import Enum
import asyncio


@dataclass
class Entity:
    """Knowledge graph entity"""
    id: str
    type: str  # person, place, organization, concept, etc.
    name: str
    properties: Dict[str, Any]


@dataclass
class Relationship:
    """Relationship between entities"""
    from_entity: str
    to_entity: str
    type: str  # created, works_for, located_in, etc.
    properties: Dict[str, Any]


class EntityType(str, Enum):
    """Common entity types"""
    PERSON = "person"
    ORGANIZATION = "organization"
    LOCATION = "location"
    CONCEPT = "concept"
    EVENT = "event"
    PRODUCT = "product"
    DATE = "date"
    OTHER = "other"


class RelationType(str, Enum):
    """Common relationship types"""
    CREATED = "created"
    WORKS_FOR = "works_for"
    LOCATED_IN = "located_in"
    PART_OF = "part_of"
    RELATED_TO = "related_to"
    HAPPENED_ON = "happened_on"
    MENTIONED_IN = "mentioned_in"


class KnowledgeGraph:
    """
    Knowledge graph using Neo4j
    
    Features:
    - Entity storage and retrieval
    - Relationship mapping
    - Graph traversal and queries
    - Cypher query support
    - Reasoning and inference
    """
    
    def __init__(
        self,
        uri: str = "bolt://localhost:7687",
        username: str = "neo4j",
        password: str = "password"
    ):
        """
        Initialize knowledge graph
        
        Args:
            uri: Neo4j connection URI
            username: Database username
            password: Database password
        """
        self.uri = uri
        self.username = username
        self.password = password
        self.driver = None
        
        print(f"🕸️ Knowledge Graph initialized")
        print(f"   URI: {uri}")
    
    def connect(self):
        """Connect to Neo4j database"""
        try:
            from neo4j import GraphDatabase
            
            print(f"🔗 Connecting to Neo4j...")
            self.driver = GraphDatabase.driver(
                self.uri,
                auth=(self.username, self.password)
            )
            
            # Test connection
            with self.driver.session() as session:
                result = session.run("RETURN 1")
                result.single()
            
            print(f"✅ Connected to Neo4j")
        
        except ImportError:
            print("❌ neo4j driver not installed")
            print("   Run: pip install neo4j")
            raise
        except Exception as e:
            print(f"❌ Connection failed: {e}")
            print("   Make sure Neo4j is running:")
            print("   docker run -p 7474:7474 -p 7687:7687 neo4j")
            raise
    
    def close(self):
        """Close database connection"""
        if self.driver:
            self.driver.close()
            print("🔌 Disconnected from Neo4j")
    
    def add_entity(self, entity: Entity) -> str:
        """
        Add entity to knowledge graph
        
        Args:
            entity: Entity to add
        
        Returns:
            Entity ID
        """
        if not self.driver:
            self.connect()
        
        with self.driver.session() as session:
            result = session.run(
                """
                MERGE (e:Entity {id: $id})
                SET e.type = $type,
                    e.name = $name,
                    e += $properties
                RETURN e.id
                """,
                id=entity.id,
                type=entity.type,
                name=entity.name,
                properties=entity.properties
            )
            
            return result.single()[0]
    
    def add_relationship(self, relationship: Relationship):
        """
        Add relationship between entities
        
        Args:
            relationship: Relationship to add
        """
        if not self.driver:
            self.connect()
        
        with self.driver.session() as session:
            session.run(
                f"""
                MATCH (from:Entity {{id: $from_id}})
                MATCH (to:Entity {{id: $to_id}})
                MERGE (from)-[r:{relationship.type.upper()}]->(to)
                SET r += $properties
                """,
                from_id=relationship.from_entity,
                to_id=relationship.to_entity,
                properties=relationship.properties
            )
    
    def get_entity(self, entity_id: str) -> Optional[Entity]:
        """Get entity by ID"""
        if not self.driver:
            self.connect()
        
        with self.driver.session() as session:
            result = session.run(
                """
                MATCH (e:Entity {id: $id})
                RETURN e
                """,
                id=entity_id
            )
            
            record = result.single()
            if not record:
                return None
            
            node = record[0]
            return Entity(
                id=node['id'],
                type=node['type'],
                name=node['name'],
                properties={k: v for k, v in dict(node).items() 
                           if k not in ['id', 'type', 'name']}
            )
    
    def find_entities(
        self,
        entity_type: Optional[str] = None,
        name_pattern: Optional[str] = None,
        limit: int = 10
    ) -> List[Entity]:
        """
        Find entities by type or name pattern
        
        Args:
            entity_type: Filter by entity type
            name_pattern: Name pattern (supports wildcards)
            limit: Maximum number of results
        
        Returns:
            List of matching entities
        """
        if not self.driver:
            self.connect()
        
        # Build query
        conditions = []
        params = {'limit': limit}
        
        if entity_type:
            conditions.append("e.type = $type")
            params['type'] = entity_type
        
        if name_pattern:
            conditions.append("e.name =~ $pattern")
            params['pattern'] = f"(?i).*{name_pattern}.*"
        
        where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""
        
        with self.driver.session() as session:
            result = session.run(
                f"""
                MATCH (e:Entity)
                {where_clause}
                RETURN e
                LIMIT $limit
                """,
                **params
            )
            
            entities = []
            for record in result:
                node = record[0]
                entities.append(Entity(
                    id=node['id'],
                    type=node['type'],
                    name=node['name'],
                    properties={k: v for k, v in dict(node).items() 
                               if k not in ['id', 'type', 'name']}
                ))
            
            return entities
    
    def get_relationships(
        self,
        entity_id: str,
        direction: str = "both"  # outgoing, incoming, both
    ) -> List[Tuple[Relationship, Entity]]:
        """
        Get relationships for an entity
        
        Args:
            entity_id: Entity ID
            direction: Relationship direction
        
        Returns:
            List of (relationship, related_entity) tuples
        """
        if not self.driver:
            self.connect()
        
        if direction == "outgoing":
            query = """
                MATCH (e:Entity {id: $id})-[r]->(other:Entity)
                RETURN r, other
            """
        elif direction == "incoming":
            query = """
                MATCH (other:Entity)-[r]->(e:Entity {id: $id})
                RETURN r, other
            """
        else:  # both
            query = """
                MATCH (e:Entity {id: $id})-[r]-(other:Entity)
                RETURN r, other
            """
        
        with self.driver.session() as session:
            result = session.run(query, id=entity_id)
            
            relationships = []
            for record in result:
                rel_data = record[0]
                other_node = record[1]
                
                # Determine direction
                rel_type = type(rel_data).__name__
                
                relationship = Relationship(
                    from_entity=entity_id,
                    to_entity=other_node['id'],
                    type=rel_type.lower(),
                    properties=dict(rel_data)
                )
                
                entity = Entity(
                    id=other_node['id'],
                    type=other_node['type'],
                    name=other_node['name'],
                    properties={k: v for k, v in dict(other_node).items() 
                               if k not in ['id', 'type', 'name']}
                )
                
                relationships.append((relationship, entity))
            
            return relationships
    
    def find_path(
        self,
        from_entity: str,
        to_entity: str,
        max_depth: int = 3
    ) -> Optional[List[Entity]]:
        """
        Find shortest path between entities
        
        Args:
            from_entity: Starting entity ID
            to_entity: Target entity ID
            max_depth: Maximum path length
        
        Returns:
            List of entities in path, or None if no path exists
        """
        if not self.driver:
            self.connect()
        
        with self.driver.session() as session:
            result = session.run(
                """
                MATCH path = shortestPath(
                    (from:Entity {id: $from_id})-[*..%d]-(to:Entity {id: $to_id})
                )
                RETURN nodes(path) as entities
                """ % max_depth,
                from_id=from_entity,
                to_id=to_entity
            )
            
            record = result.single()
            if not record:
                return None
            
            path = []
            for node in record['entities']:
                path.append(Entity(
                    id=node['id'],
                    type=node['type'],
                    name=node['name'],
                    properties={k: v for k, v in dict(node).items() 
                               if k not in ['id', 'type', 'name']}
                ))
            
            return path
    
    def query(self, cypher_query: str, **params) -> List[Dict]:
        """
        Execute custom Cypher query
        
        Args:
            cypher_query: Cypher query string
            **params: Query parameters
        
        Returns:
            List of result dictionaries
        """
        if not self.driver:
            self.connect()
        
        with self.driver.session() as session:
            result = session.run(cypher_query, **params)
            return [dict(record) for record in result]
    
    def clear(self):
        """Clear all data (use with caution!)"""
        if not self.driver:
            self.connect()
        
        with self.driver.session() as session:
            session.run("MATCH (n) DETACH DELETE n")
        
        print("⚠️  Knowledge graph cleared")
    
    def __enter__(self):
        """Context manager entry"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()


# Example usage and testing
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║      🕸️  JARVIS KNOWLEDGE GRAPH TESTER 🕸️      ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    try:
        # Create knowledge graph
        kg = KnowledgeGraph(
            uri="bolt://localhost:7687",
            username="neo4j",
            password="password"
        )
        
        kg.connect()
        
        # Clear existing data
        kg.clear()
        
        print("\n📝 Building Marvel Universe Knowledge Graph...\n")
        
        # Add entities
        entities = [
            Entity(
                id="tony_stark",
                type=EntityType.PERSON,
                name="Tony Stark",
                properties={"alias": "Iron Man", "occupation": "Inventor"}
            ),
            Entity(
                id="jarvis",
                type=EntityType.CONCEPT,
                name="JARVIS",
                properties={"full_name": "Just A Rather Very Intelligent System"}
            ),
            Entity(
                id="stark_industries",
                type=EntityType.ORGANIZATION,
                name="Stark Industries",
                properties={"industry": "Technology"}
            ),
            Entity(
                id="arc_reactor",
                type=EntityType.PRODUCT,
                name="Arc Reactor",
                properties={"purpose": "Power source"}
            )
        ]
        
        for entity in entities:
            kg.add_entity(entity)
            print(f"✅ Added entity: {entity.name}")
        
        # Add relationships
        relationships = [
            Relationship(
                from_entity="tony_stark",
                to_entity="jarvis",
                type=RelationType.CREATED,
                properties={"year": 2008}
            ),
            Relationship(
                from_entity="tony_stark",
                to_entity="stark_industries",
                type=RelationType.WORKS_FOR,
                properties={"role": "CEO"}
            ),
            Relationship(
                from_entity="tony_stark",
                to_entity="arc_reactor",
                type=RelationType.CREATED,
                properties={"version": "Mark I"}
            ),
        ]
        
        for rel in relationships:
            kg.add_relationship(rel)
            print(f"✅ Added relationship: {rel.type}")
        
        # Query knowledge graph
        print("\n🔍 Testing Queries:\n")
        print("=" * 60)
        
        # Find Tony Stark's relationships
        print("\n1. Tony Stark's relationships:")
        rels = kg.get_relationships("tony_stark", direction="outgoing")
        for rel, entity in rels:
            print(f"   - {rel.type} → {entity.name}")
        
        # Find path
        print("\n2. Path from Tony Stark to JARVIS:")
        path = kg.find_path("tony_stark", "jarvis")
        if path:
            print(f"   {' → '.join([e.name for e in path])}")
        
        # Find all people
        print("\n3. All people in graph:")
        people = kg.find_entities(entity_type=EntityType.PERSON)
        for person in people:
            print(f"   - {person.name}")
        
        print("\n" + "=" * 60)
        print("\n✅ Knowledge graph test complete!")
        
        kg.close()
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        print("\n💡 Make sure Neo4j is running:")
        print("   docker run -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/password neo4j")
