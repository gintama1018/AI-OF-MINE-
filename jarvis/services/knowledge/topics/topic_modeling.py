"""
📊 JARVIS Topic Modeling System
Detect topics and classify conversations
"""

from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime
import numpy as np


@dataclass
class Topic:
    """A detected topic"""
    id: int
    label: str
    keywords: List[str]
    confidence: float
    document_count: int = 0
    metadata: Dict[str, any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


@dataclass
class DocumentTopic:
    """Document with assigned topics"""
    document: str
    topics: List[Tuple[int, float]]  # (topic_id, probability)
    primary_topic: Optional[Topic] = None
    metadata: Dict[str, any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


class BERTopicModeler:
    """
    Topic modeling using BERTopic
    
    BERTopic uses transformers for semantic understanding
    """
    
    def __init__(
        self,
        min_topic_size: int = 10,
        nr_topics: Optional[int] = None,
        language: str = "english"
    ):
        """
        Initialize BERTopic modeler
        
        Args:
            min_topic_size: Minimum documents per topic
            nr_topics: Number of topics (auto if None)
            language: Language for stopwords
        """
        self.min_topic_size = min_topic_size
        self.nr_topics = nr_topics
        self.language = language
        self.model = None
        self.topics = []
        
        print(f"📊 Initializing BERTopic modeler...")
        self._init_bertopic()
    
    def _init_bertopic(self):
        """Initialize BERTopic"""
        try:
            from bertopic import BERTopic
            
            self.model = BERTopic(
                min_topic_size=self.min_topic_size,
                nr_topics=self.nr_topics,
                language=self.language,
                calculate_probabilities=True
            )
            
            print(f"✅ BERTopic initialized")
            print(f"   Min topic size: {self.min_topic_size}")
            print(f"   Language: {self.language}")
            
        except ImportError:
            print("⚠️  BERTopic not installed. Run: pip install bertopic")
            self.model = None
    
    def fit(self, documents: List[str]) -> List[Topic]:
        """
        Fit topic model on documents
        
        Args:
            documents: List of documents
        
        Returns:
            Discovered topics
        """
        if not self.model:
            raise RuntimeError("BERTopic not available")
        
        print(f"\n📊 Fitting topic model on {len(documents)} documents...")
        
        # Fit model
        topics, probs = self.model.fit_transform(documents)
        
        # Extract topic information
        topic_info = self.model.get_topic_info()
        
        self.topics = []
        for idx, row in topic_info.iterrows():
            if row['Topic'] == -1:  # Skip outlier topic
                continue
            
            # Get top keywords
            topic_words = self.model.get_topic(row['Topic'])
            keywords = [word for word, _ in topic_words[:10]] if topic_words else []
            
            topic = Topic(
                id=row['Topic'],
                label=row.get('Name', f"Topic {row['Topic']}"),
                keywords=keywords,
                confidence=1.0,
                document_count=row['Count'],
                metadata={'representative_docs': row.get('Representative_Docs', [])}
            )
            
            self.topics.append(topic)
        
        print(f"✅ Discovered {len(self.topics)} topics")
        
        return self.topics
    
    def predict(self, documents: List[str]) -> List[DocumentTopic]:
        """
        Predict topics for new documents
        
        Args:
            documents: Documents to classify
        
        Returns:
            Documents with assigned topics
        """
        if not self.model:
            raise RuntimeError("BERTopic not available")
        
        print(f"🔍 Predicting topics for {len(documents)} documents...")
        
        # Predict
        topics, probs = self.model.transform(documents)
        
        results = []
        for doc, topic_id, prob in zip(documents, topics, probs):
            # Get topic probabilities
            topic_probs = [(topic_id, float(prob))]
            
            # Find primary topic
            primary = None
            if topic_id != -1:
                primary = next((t for t in self.topics if t.id == topic_id), None)
            
            results.append(DocumentTopic(
                document=doc,
                topics=topic_probs,
                primary_topic=primary
            ))
        
        return results
    
    def get_topic_words(self, topic_id: int, top_n: int = 10) -> List[Tuple[str, float]]:
        """Get top words for a topic"""
        if not self.model:
            return []
        
        topic_words = self.model.get_topic(topic_id)
        return topic_words[:top_n] if topic_words else []
    
    def visualize_topics(self) -> any:
        """Visualize topics (requires plotly)"""
        if not self.model:
            return None
        
        try:
            fig = self.model.visualize_topics()
            return fig
        except Exception as e:
            print(f"⚠️  Visualization failed: {e}")
            return None


class LDATopicModeler:
    """
    Topic modeling using LDA (Latent Dirichlet Allocation)
    
    Classic probabilistic topic modeling
    """
    
    def __init__(
        self,
        num_topics: int = 10,
        passes: int = 10,
        iterations: int = 100
    ):
        """
        Initialize LDA modeler
        
        Args:
            num_topics: Number of topics
            passes: Training passes
            iterations: Training iterations
        """
        self.num_topics = num_topics
        self.passes = passes
        self.iterations = iterations
        self.model = None
        self.dictionary = None
        self.topics = []
        
        print(f"📊 LDA Topic Modeler initialized")
        print(f"   Topics: {num_topics}")
    
    def fit(self, documents: List[str]) -> List[Topic]:
        """
        Fit LDA model
        
        Args:
            documents: List of documents
        
        Returns:
            Discovered topics
        """
        try:
            from gensim import corpora
            from gensim.models import LdaModel
            from gensim.parsing.preprocessing import preprocess_string
            
        except ImportError:
            print("⚠️  gensim not installed. Run: pip install gensim")
            return []
        
        print(f"\n📊 Fitting LDA on {len(documents)} documents...")
        
        # Preprocess documents
        processed_docs = [preprocess_string(doc) for doc in documents]
        
        # Create dictionary
        self.dictionary = corpora.Dictionary(processed_docs)
        
        # Filter extremes
        self.dictionary.filter_extremes(no_below=2, no_above=0.5)
        
        # Create corpus
        corpus = [self.dictionary.doc2bow(doc) for doc in processed_docs]
        
        # Train LDA
        print("🔄 Training LDA model...")
        self.model = LdaModel(
            corpus=corpus,
            id2word=self.dictionary,
            num_topics=self.num_topics,
            passes=self.passes,
            iterations=self.iterations,
            random_state=42
        )
        
        # Extract topics
        self.topics = []
        for topic_id in range(self.num_topics):
            # Get top words
            topic_words = self.model.show_topic(topic_id, topn=10)
            keywords = [word for word, _ in topic_words]
            
            topic = Topic(
                id=topic_id,
                label=f"Topic {topic_id}: {', '.join(keywords[:3])}",
                keywords=keywords,
                confidence=1.0
            )
            
            self.topics.append(topic)
        
        print(f"✅ Discovered {len(self.topics)} topics")
        
        return self.topics
    
    def predict(self, documents: List[str]) -> List[DocumentTopic]:
        """Predict topics for documents"""
        if not self.model or not self.dictionary:
            raise RuntimeError("Model not fitted")
        
        from gensim.parsing.preprocessing import preprocess_string
        
        results = []
        for doc in documents:
            # Preprocess
            processed = preprocess_string(doc)
            bow = self.dictionary.doc2bow(processed)
            
            # Get topic distribution
            topic_dist = self.model.get_document_topics(bow)
            
            # Find primary topic
            if topic_dist:
                primary_id = max(topic_dist, key=lambda x: x[1])[0]
                primary = self.topics[primary_id]
            else:
                primary = None
            
            results.append(DocumentTopic(
                document=doc,
                topics=topic_dist,
                primary_topic=primary
            ))
        
        return results


class TopicClassifier:
    """
    Classify documents into predefined topics
    
    Supervised classification using pre-labeled topics
    """
    
    def __init__(self, topics: List[str]):
        """
        Initialize topic classifier
        
        Args:
            topics: List of topic labels
        """
        self.topics = topics
        self.model = None
        self.vectorizer = None
        
        print(f"📂 Topic Classifier initialized")
        print(f"   Topics: {', '.join(topics)}")
    
    def train(
        self,
        documents: List[str],
        labels: List[str]
    ):
        """
        Train classifier
        
        Args:
            documents: Training documents
            labels: Document labels
        """
        try:
            from sklearn.feature_extraction.text import TfidfVectorizer
            from sklearn.naive_bayes import MultinomialNB
            from sklearn.pipeline import Pipeline
            
        except ImportError:
            print("⚠️  scikit-learn not installed. Run: pip install scikit-learn")
            return
        
        print(f"\n🔄 Training classifier on {len(documents)} documents...")
        
        # Create pipeline
        self.model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, stop_words='english')),
            ('clf', MultinomialNB())
        ])
        
        # Train
        self.model.fit(documents, labels)
        
        print("✅ Classifier trained")
    
    def predict(self, documents: List[str]) -> List[str]:
        """
        Predict topics for documents
        
        Args:
            documents: Documents to classify
        
        Returns:
            Predicted topics
        """
        if not self.model:
            raise RuntimeError("Model not trained")
        
        predictions = self.model.predict(documents)
        return predictions
    
    def predict_proba(self, documents: List[str]) -> List[Dict[str, float]]:
        """Predict with probabilities"""
        if not self.model:
            raise RuntimeError("Model not trained")
        
        probas = self.model.predict_proba(documents)
        
        results = []
        for proba in probas:
            topic_probs = {
                topic: float(prob)
                for topic, prob in zip(self.topics, proba)
            }
            results.append(topic_probs)
        
        return results


class TopicDetectionPipeline:
    """
    Complete topic detection pipeline
    
    Automatically detect topics in conversations and documents
    """
    
    def __init__(
        self,
        method: str = "bertopic",
        num_topics: int = 10
    ):
        """
        Initialize topic detection pipeline
        
        Args:
            method: Topic modeling method (bertopic, lda)
            num_topics: Number of topics
        """
        self.method = method
        self.num_topics = num_topics
        
        if method == "bertopic":
            self.modeler = BERTopicModeler(min_topic_size=5)
        elif method == "lda":
            self.modeler = LDATopicModeler(num_topics=num_topics)
        else:
            raise ValueError(f"Unknown method: {method}")
        
        print(f"📊 Topic Detection Pipeline initialized ({method})")
    
    def detect_topics(
        self,
        documents: List[str],
        fit_new: bool = True
    ) -> List[Topic]:
        """
        Detect topics in documents
        
        Args:
            documents: Documents to analyze
            fit_new: Fit new model or use existing
        
        Returns:
            Detected topics
        """
        print(f"\n📊 Detecting topics in {len(documents)} documents...")
        
        if fit_new:
            topics = self.modeler.fit(documents)
        else:
            # Use existing model to predict
            doc_topics = self.modeler.predict(documents)
            topics = list(set([dt.primary_topic for dt in doc_topics if dt.primary_topic]))
        
        return topics
    
    def classify_documents(
        self,
        documents: List[str]
    ) -> List[DocumentTopic]:
        """Classify documents into topics"""
        return self.modeler.predict(documents)
    
    def get_topic_summary(self) -> Dict[str, any]:
        """Get summary of detected topics"""
        if not hasattr(self.modeler, 'topics') or not self.modeler.topics:
            return {'topics': [], 'count': 0}
        
        return {
            'topics': [
                {
                    'id': t.id,
                    'label': t.label,
                    'keywords': t.keywords[:5],
                    'documents': t.document_count
                }
                for t in self.modeler.topics
            ],
            'count': len(self.modeler.topics)
        }


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║       📊 JARVIS TOPIC MODELING DEMO 📊          ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Sample documents
    documents = [
        "Tony Stark built the Iron Man suit using advanced technology.",
        "The Arc Reactor powers the Iron Man armor and provides clean energy.",
        "JARVIS is an AI assistant created by Tony Stark for managing systems.",
        "Stark Industries manufactures weapons and advanced technology.",
        "Captain America leads the Avengers team of superheroes.",
        "Thor wields Mjolnir and has powers of lightning and thunder.",
        "Black Widow is a skilled spy and combat expert.",
        "The Hulk transforms when Bruce Banner gets angry.",
        "Spider-Man swings through New York City fighting crime.",
        "Doctor Strange practices mystical arts and protects reality.",
    ]
    
    # Try LDA (doesn't require heavy dependencies)
    print("\n🔄 Testing LDA Topic Modeling...")
    pipeline = TopicDetectionPipeline(method="lda", num_topics=3)
    
    try:
        topics = pipeline.detect_topics(documents)
        
        print(f"\n📊 Discovered Topics:")
        for topic in topics:
            print(f"\n  {topic.label}")
            print(f"  Keywords: {', '.join(topic.keywords[:5])}")
        
        # Classify new document
        new_doc = ["Iron Man uses repulsor technology to fly."]
        classified = pipeline.classify_documents(new_doc)
        
        print(f"\n🔍 Classification Example:")
        print(f"  Document: {new_doc[0]}")
        if classified[0].primary_topic:
            print(f"  Primary Topic: {classified[0].primary_topic.label}")
        
        print("\n✅ Topic modeling system ready!")
        
    except Exception as e:
        print(f"\n⚠️  Error: {e}")
        print("   Install dependencies: pip install gensim scikit-learn")
        print("   For BERTopic: pip install bertopic")
