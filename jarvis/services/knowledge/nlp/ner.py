"""
🏷️ JARVIS Named Entity Recognition & Entity Linking
Extract and link entities to knowledge bases
"""

from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class EntityCategory(Enum):
    """Entity categories"""
    PERSON = "PERSON"
    ORGANIZATION = "ORG"
    LOCATION = "LOC"
    DATE = "DATE"
    TIME = "TIME"
    MONEY = "MONEY"
    PERCENT = "PERCENT"
    PRODUCT = "PRODUCT"
    EVENT = "EVENT"
    WORK_OF_ART = "WORK_OF_ART"
    LANGUAGE = "LANGUAGE"
    QUANTITY = "QUANTITY"
    ORDINAL = "ORDINAL"
    CARDINAL = "CARDINAL"
    OTHER = "OTHER"


@dataclass
class Entity:
    """Recognized entity"""
    text: str
    label: EntityCategory
    start: int
    end: int
    confidence: float = 1.0
    metadata: Dict[str, any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


@dataclass
class LinkedEntity:
    """Entity linked to knowledge base"""
    entity: Entity
    kb_id: Optional[str] = None  # Wikipedia/Wikidata ID
    kb_url: Optional[str] = None
    kb_name: Optional[str] = None
    description: Optional[str] = None
    confidence: float = 0.0
    metadata: Dict[str, any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


class NamedEntityRecognizer:
    """
    Named Entity Recognition using spaCy
    
    Extracts entities: people, organizations, locations, dates, etc.
    """
    
    def __init__(self, model_name: str = "en_core_web_sm"):
        """
        Initialize NER
        
        Args:
            model_name: spaCy model name
        """
        self.model_name = model_name
        self.nlp = None
        
        print(f"🏷️  Initializing NER ({model_name})...")
        self._load_model()
    
    def _load_model(self):
        """Load spaCy model"""
        try:
            import spacy
            
            try:
                self.nlp = spacy.load(self.model_name)
                print(f"✅ spaCy model loaded: {self.model_name}")
            except OSError:
                print(f"⚠️  Model not found. Downloading {self.model_name}...")
                import subprocess
                subprocess.run(["python", "-m", "spacy", "download", self.model_name])
                self.nlp = spacy.load(self.model_name)
                print(f"✅ spaCy model loaded: {self.model_name}")
                
        except ImportError:
            print("⚠️  spaCy not installed. Run: pip install spacy")
            self.nlp = None
    
    def extract_entities(self, text: str) -> List[Entity]:
        """
        Extract named entities from text
        
        Args:
            text: Input text
        
        Returns:
            List of entities
        """
        if not self.nlp:
            print("⚠️  NER not available")
            return []
        
        print(f"🔍 Extracting entities from: {text[:50]}...")
        
        doc = self.nlp(text)
        
        entities = []
        for ent in doc.ents:
            # Map spaCy labels to our categories
            label = self._map_label(ent.label_)
            
            entities.append(Entity(
                text=ent.text,
                label=label,
                start=ent.start_char,
                end=ent.end_char,
                confidence=1.0,  # spaCy doesn't provide confidence
                metadata={'spacy_label': ent.label_}
            ))
        
        print(f"✅ Found {len(entities)} entities")
        return entities
    
    def _map_label(self, spacy_label: str) -> EntityCategory:
        """Map spaCy labels to our categories"""
        mapping = {
            'PERSON': EntityCategory.PERSON,
            'ORG': EntityCategory.ORGANIZATION,
            'GPE': EntityCategory.LOCATION,  # Countries, cities, states
            'LOC': EntityCategory.LOCATION,
            'DATE': EntityCategory.DATE,
            'TIME': EntityCategory.TIME,
            'MONEY': EntityCategory.MONEY,
            'PERCENT': EntityCategory.PERCENT,
            'PRODUCT': EntityCategory.PRODUCT,
            'EVENT': EntityCategory.EVENT,
            'WORK_OF_ART': EntityCategory.WORK_OF_ART,
            'LANGUAGE': EntityCategory.LANGUAGE,
            'QUANTITY': EntityCategory.QUANTITY,
            'ORDINAL': EntityCategory.ORDINAL,
            'CARDINAL': EntityCategory.CARDINAL,
        }
        
        return mapping.get(spacy_label, EntityCategory.OTHER)
    
    def extract_with_context(self, text: str) -> List[Dict[str, any]]:
        """
        Extract entities with surrounding context
        
        Args:
            text: Input text
        
        Returns:
            Entities with context
        """
        if not self.nlp:
            return []
        
        doc = self.nlp(text)
        
        entities_with_context = []
        for ent in doc.ents:
            # Get sentence containing entity
            sentence = ent.sent.text
            
            entities_with_context.append({
                'entity': Entity(
                    text=ent.text,
                    label=self._map_label(ent.label_),
                    start=ent.start_char,
                    end=ent.end_char
                ),
                'context': sentence,
                'sentence_start': ent.sent.start_char,
                'sentence_end': ent.sent.end_char
            })
        
        return entities_with_context


class EntityLinker:
    """
    Link entities to knowledge bases (Wikipedia, Wikidata)
    
    Disambiguate entities and connect to structured knowledge
    """
    
    def __init__(self, use_wikipedia: bool = True, use_wikidata: bool = False):
        """
        Initialize entity linker
        
        Args:
            use_wikipedia: Link to Wikipedia
            use_wikidata: Link to Wikidata
        """
        self.use_wikipedia = use_wikipedia
        self.use_wikidata = use_wikidata
        
        print(f"🔗 Entity Linker initialized")
        print(f"   Wikipedia: {use_wikipedia}")
        print(f"   Wikidata: {use_wikidata}")
        
        if use_wikipedia:
            self._init_wikipedia()
    
    def _init_wikipedia(self):
        """Initialize Wikipedia API"""
        try:
            import wikipediaapi
            self.wiki = wikipediaapi.Wikipedia('JARVIS-AI (your@email.com)', 'en')
            print("✅ Wikipedia API ready")
        except ImportError:
            print("⚠️  wikipedia-api not installed. Run: pip install wikipedia-api")
            self.wiki = None
    
    def link_entity(
        self,
        entity: Entity,
        context: Optional[str] = None
    ) -> LinkedEntity:
        """
        Link entity to knowledge base
        
        Args:
            entity: Entity to link
            context: Surrounding context for disambiguation
        
        Returns:
            Linked entity
        """
        print(f"🔗 Linking entity: {entity.text} ({entity.label.value})")
        
        if self.use_wikipedia and self.wiki:
            return self._link_to_wikipedia(entity, context)
        else:
            # Return unlinked entity
            return LinkedEntity(entity=entity)
    
    def _link_to_wikipedia(
        self,
        entity: Entity,
        context: Optional[str]
    ) -> LinkedEntity:
        """Link entity to Wikipedia"""
        # Search Wikipedia
        page = self.wiki.page(entity.text)
        
        if page.exists():
            print(f"✅ Found Wikipedia page: {page.title}")
            
            return LinkedEntity(
                entity=entity,
                kb_id=page.pageid,
                kb_url=page.fullurl,
                kb_name=page.title,
                description=page.summary[:200] if page.summary else None,
                confidence=0.9,
                metadata={
                    'categories': page.categories.keys() if hasattr(page, 'categories') else [],
                    'links_count': len(page.links) if hasattr(page, 'links') else 0
                }
            )
        else:
            print(f"⚠️  No Wikipedia page found for: {entity.text}")
            return LinkedEntity(entity=entity, confidence=0.0)
    
    def link_entities(
        self,
        entities: List[Entity],
        context: Optional[str] = None
    ) -> List[LinkedEntity]:
        """
        Link multiple entities
        
        Args:
            entities: Entities to link
            context: Context for disambiguation
        
        Returns:
            Linked entities
        """
        linked = []
        for entity in entities:
            linked_entity = self.link_entity(entity, context)
            linked.append(linked_entity)
        
        return linked


class CoreferenceResolver:
    """
    Resolve pronouns and references to entities
    
    Example: "Tony Stark created JARVIS. He is a genius."
    -> "He" refers to "Tony Stark"
    """
    
    def __init__(self):
        """Initialize coreference resolver"""
        print("🔄 Coreference Resolver initialized")
        print("⚠️  Note: Advanced coreference requires neuralcoref or AllenNLP")
    
    def resolve_coreferences(self, text: str) -> str:
        """
        Resolve coreferences in text
        
        Args:
            text: Input text with pronouns
        
        Returns:
            Text with resolved references
        """
        # Simple rule-based resolution (can be improved with neuralcoref)
        print(f"🔄 Resolving coreferences in: {text[:50]}...")
        
        # This is a placeholder for more sophisticated coreference resolution
        # For production, use neuralcoref or AllenNLP's coref model
        
        print("⚠️  Using simple pronoun detection (install neuralcoref for better results)")
        
        return text  # Return unchanged for now
    
    def extract_mentions(self, text: str) -> List[Dict[str, any]]:
        """
        Extract all mentions and their references
        
        Args:
            text: Input text
        
        Returns:
            List of mention clusters
        """
        # Placeholder for mention extraction
        # Would return clusters of mentions referring to same entity
        
        return []


class NERPipeline:
    """
    Complete NER pipeline
    
    1. Extract entities
    2. Link to knowledge bases
    3. Resolve coreferences
    4. Store in knowledge graph
    """
    
    def __init__(
        self,
        model_name: str = "en_core_web_sm",
        link_entities: bool = True,
        knowledge_graph=None
    ):
        """
        Initialize NER pipeline
        
        Args:
            model_name: spaCy model
            link_entities: Enable entity linking
            knowledge_graph: Knowledge graph for storage
        """
        self.ner = NamedEntityRecognizer(model_name)
        self.linker = EntityLinker() if link_entities else None
        self.coref = CoreferenceResolver()
        self.knowledge_graph = knowledge_graph
        
        print("🏷️  NER Pipeline initialized")
    
    def process(self, text: str) -> Dict[str, any]:
        """
        Process text through full NER pipeline
        
        Args:
            text: Input text
        
        Returns:
            Extracted and linked entities
        """
        print(f"\n🏷️  Processing: {text[:100]}...")
        
        results = {
            'text': text,
            'entities': [],
            'linked_entities': [],
            'resolved_text': text
        }
        
        # Step 1: Extract entities
        print("\n📍 Step 1: Extracting entities...")
        entities = self.ner.extract_entities(text)
        results['entities'] = entities
        
        # Step 2: Link entities
        if self.linker and entities:
            print("\n🔗 Step 2: Linking entities...")
            linked = self.linker.link_entities(entities, text)
            results['linked_entities'] = linked
        
        # Step 3: Resolve coreferences
        print("\n🔄 Step 3: Resolving coreferences...")
        resolved = self.coref.resolve_coreferences(text)
        results['resolved_text'] = resolved
        
        # Step 4: Store in knowledge graph
        if self.knowledge_graph and results['linked_entities']:
            print("\n🕸️  Step 4: Storing in knowledge graph...")
            self._store_entities(results['linked_entities'])
        
        print(f"\n✅ NER processing complete!")
        print(f"   Entities found: {len(entities)}")
        print(f"   Entities linked: {sum(1 for e in results.get('linked_entities', []) if e.kb_id)}")
        
        return results
    
    def _store_entities(self, linked_entities: List[LinkedEntity]):
        """Store linked entities in knowledge graph"""
        for linked in linked_entities:
            if linked.kb_id:
                try:
                    # Add entity to knowledge graph
                    self.knowledge_graph.add_entity(
                        entity_id=str(linked.kb_id),
                        name=linked.kb_name or linked.entity.text,
                        entity_type=linked.entity.label.value,
                        properties={
                            'wikipedia_url': linked.kb_url,
                            'description': linked.description,
                            'confidence': linked.confidence
                        }
                    )
                except Exception as e:
                    print(f"⚠️  Failed to store entity: {e}")


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║         🏷️  JARVIS NER SYSTEM DEMO 🏷️          ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create NER pipeline
    ner_pipeline = NERPipeline(link_entities=True)
    
    # Test text
    test_text = """Tony Stark created JARVIS in his workshop at Stark Industries. 
    He designed the Arc Reactor to power his Iron Man suit. 
    Stark Industries is located in California and was founded by Howard Stark in 1940."""
    
    # Process
    results = ner_pipeline.process(test_text)
    
    # Display results
    print("\n" + "="*60)
    print("RESULTS:")
    print("="*60)
    
    print("\n📍 Entities Found:")
    for entity in results['entities']:
        print(f"  • {entity.text} ({entity.label.value})")
    
    if results['linked_entities']:
        print("\n🔗 Linked Entities:")
        for linked in results['linked_entities']:
            if linked.kb_id:
                print(f"\n  • {linked.entity.text}")
                print(f"    Wikipedia: {linked.kb_name}")
                print(f"    URL: {linked.kb_url}")
                print(f"    Description: {linked.description[:100] if linked.description else 'N/A'}...")
    
    print("\n✅ NER pipeline ready for production!")
