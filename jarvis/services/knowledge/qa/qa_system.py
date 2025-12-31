"""
❓ JARVIS Question Answering System
Intelligent question understanding and answer extraction
"""

import re
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class QuestionType(Enum):
    """Types of questions"""
    FACTOID = "factoid"  # Who, what, when, where
    DEFINITION = "definition"  # What is X?
    EXPLANATION = "explanation"  # Why, how
    YES_NO = "yes_no"  # Yes/no questions
    LIST = "list"  # Questions expecting multiple items
    COMPARISON = "comparison"  # Comparison questions
    OPINION = "opinion"  # Opinion-based questions
    UNKNOWN = "unknown"


@dataclass
class Question:
    """Parsed question"""
    text: str
    type: QuestionType
    focus: Optional[str] = None  # Main entity/concept
    keywords: List[str] = None
    entities: List[str] = None
    
    def __post_init__(self):
        if self.keywords is None:
            self.keywords = []
        if self.entities is None:
            self.entities = []


@dataclass
class Answer:
    """Question answer"""
    text: str
    confidence: float
    evidence: List[str]
    sources: List[Dict[str, any]]
    question_type: QuestionType
    
    def __post_init__(self):
        if self.evidence is None:
            self.evidence = []
        if self.sources is None:
            self.sources = []


class QuestionAnalyzer:
    """
    Analyze questions to understand intent and type
    
    Features:
    - Question type classification
    - Focus extraction (what the question is about)
    - Keyword extraction
    - Entity recognition
    """
    
    def __init__(self):
        """Initialize question analyzer"""
        self.question_patterns = {
            QuestionType.FACTOID: [
                r'^(who|what|when|where|which)\b',
                r'\b(name|date|time|place|location)\b'
            ],
            QuestionType.DEFINITION: [
                r'^what (is|are|was|were)\b',
                r'^define\b',
                r'\b(meaning|definition) of\b'
            ],
            QuestionType.EXPLANATION: [
                r'^(why|how)\b',
                r'\b(explain|describe|tell me about)\b',
                r'\b(reason|cause|process)\b'
            ],
            QuestionType.YES_NO: [
                r'^(is|are|was|were|do|does|did|can|could|will|would|should)\b',
                r'^(has|have|had)\b'
            ],
            QuestionType.LIST: [
                r'\b(list|name all|what are the)\b',
                r'\b(examples? of|types? of|kinds? of)\b'
            ],
            QuestionType.COMPARISON: [
                r'\b(compare|difference|similar|versus|vs)\b',
                r'\b(better|worse|more|less) than\b'
            ]
        }
        
        print("❓ Question Analyzer initialized")
    
    def analyze(self, question_text: str) -> Question:
        """
        Analyze question
        
        Args:
            question_text: Question text
        
        Returns:
            Parsed question
        """
        question_text = question_text.strip()
        question_lower = question_text.lower()
        
        # Classify question type
        q_type = self._classify_type(question_lower)
        
        # Extract focus (main subject)
        focus = self._extract_focus(question_text, q_type)
        
        # Extract keywords
        keywords = self._extract_keywords(question_text)
        
        return Question(
            text=question_text,
            type=q_type,
            focus=focus,
            keywords=keywords
        )
    
    def _classify_type(self, question_text: str) -> QuestionType:
        """Classify question type"""
        for q_type, patterns in self.question_patterns.items():
            for pattern in patterns:
                if re.search(pattern, question_text, re.IGNORECASE):
                    return q_type
        
        return QuestionType.UNKNOWN
    
    def _extract_focus(self, question_text: str, q_type: QuestionType) -> Optional[str]:
        """Extract main focus of question"""
        # Simple noun extraction (can be improved with NLP)
        
        # Remove question words
        focus = re.sub(r'^(who|what|when|where|why|how|which|is|are|was|were|do|does|did)\s+', '', 
                      question_text, flags=re.IGNORECASE)
        
        # Remove auxiliary verbs
        focus = re.sub(r'\b(is|are|was|were|be|been|being|do|does|did|have|has|had)\b', '', 
                      focus, flags=re.IGNORECASE)
        
        # Clean up
        focus = focus.strip()
        
        # Take first few meaningful words
        words = focus.split()[:3]
        return ' '.join(words) if words else None
    
    def _extract_keywords(self, question_text: str) -> List[str]:
        """Extract keywords from question"""
        # Remove common words
        stopwords = {'the', 'a', 'an', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
                    'do', 'does', 'did', 'have', 'has', 'had', 'what', 'which', 'who',
                    'when', 'where', 'why', 'how', 'can', 'could', 'should', 'would'}
        
        words = re.findall(r'\b\w+\b', question_text.lower())
        keywords = [w for w in words if w not in stopwords and len(w) > 2]
        
        return keywords[:10]  # Top 10 keywords


class AnswerExtractor:
    """
    Extract answers from retrieved documents
    
    Strategies:
    - Sentence ranking
    - Entity matching
    - Pattern matching for specific question types
    """
    
    def __init__(self, rag_pipeline=None):
        """
        Initialize answer extractor
        
        Args:
            rag_pipeline: RAG pipeline for document retrieval
        """
        self.rag_pipeline = rag_pipeline
        
        print("💡 Answer Extractor initialized")
    
    async def extract_answer(
        self,
        question: Question,
        context: str,
        sources: List[Dict] = None
    ) -> Answer:
        """
        Extract answer from context
        
        Args:
            question: Analyzed question
            context: Retrieved context
            sources: Source documents
        
        Returns:
            Answer with confidence
        """
        if sources is None:
            sources = []
        
        # Strategy depends on question type
        if question.type == QuestionType.YES_NO:
            return self._extract_yes_no(question, context, sources)
        elif question.type == QuestionType.FACTOID:
            return self._extract_factoid(question, context, sources)
        elif question.type == QuestionType.DEFINITION:
            return self._extract_definition(question, context, sources)
        elif question.type == QuestionType.LIST:
            return self._extract_list(question, context, sources)
        else:
            return self._extract_general(question, context, sources)
    
    def _extract_yes_no(
        self,
        question: Question,
        context: str,
        sources: List[Dict]
    ) -> Answer:
        """Extract yes/no answer"""
        # Look for affirmative/negative patterns
        context_lower = context.lower()
        
        # Simple yes/no detection
        has_yes = any(word in context_lower for word in ['yes', 'true', 'correct', 'indeed'])
        has_no = any(word in context_lower for word in ['no', 'false', 'incorrect', 'not'])
        
        if has_yes and not has_no:
            answer_text = "Yes"
            confidence = 0.7
        elif has_no and not has_yes:
            answer_text = "No"
            confidence = 0.7
        else:
            answer_text = "It's unclear from the available information."
            confidence = 0.3
        
        # Get supporting sentence
        sentences = context.split('.')
        evidence = sentences[:2] if sentences else []
        
        return Answer(
            text=answer_text,
            confidence=confidence,
            evidence=evidence,
            sources=sources,
            question_type=question.type
        )
    
    def _extract_factoid(
        self,
        question: Question,
        context: str,
        sources: List[Dict]
    ) -> Answer:
        """Extract factoid answer (who, what, when, where)"""
        # Find most relevant sentence
        sentences = [s.strip() for s in context.split('.') if s.strip()]
        
        # Score sentences by keyword overlap
        scored_sentences = []
        for sent in sentences:
            score = sum(1 for kw in question.keywords if kw.lower() in sent.lower())
            scored_sentences.append((sent, score))
        
        # Get top sentence
        scored_sentences.sort(key=lambda x: x[1], reverse=True)
        
        if scored_sentences:
            answer_text = scored_sentences[0][0]
            confidence = min(0.9, scored_sentences[0][1] / len(question.keywords)) if question.keywords else 0.5
            evidence = [s[0] for s in scored_sentences[:3]]
        else:
            answer_text = "I couldn't find a specific answer."
            confidence = 0.0
            evidence = []
        
        return Answer(
            text=answer_text,
            confidence=confidence,
            evidence=evidence,
            sources=sources,
            question_type=question.type
        )
    
    def _extract_definition(
        self,
        question: Question,
        context: str,
        sources: List[Dict]
    ) -> Answer:
        """Extract definition answer"""
        # Look for definition patterns
        sentences = [s.strip() for s in context.split('.') if s.strip()]
        
        definition_patterns = [
            r'is (a|an) .+',
            r'refers to .+',
            r'means .+',
            r'defined as .+'
        ]
        
        # Find sentences with definition patterns
        definition_sentences = []
        for sent in sentences:
            for pattern in definition_patterns:
                if re.search(pattern, sent, re.IGNORECASE):
                    definition_sentences.append(sent)
                    break
        
        if definition_sentences:
            answer_text = definition_sentences[0]
            confidence = 0.8
            evidence = definition_sentences[:2]
        else:
            # Fall back to first relevant sentence
            answer_text = sentences[0] if sentences else "No definition found."
            confidence = 0.4 if sentences else 0.0
            evidence = sentences[:2]
        
        return Answer(
            text=answer_text,
            confidence=confidence,
            evidence=evidence,
            sources=sources,
            question_type=question.type
        )
    
    def _extract_list(
        self,
        question: Question,
        context: str,
        sources: List[Dict]
    ) -> Answer:
        """Extract list answer"""
        # Look for enumerated items
        items = []
        
        # Find numbered lists
        numbered = re.findall(r'\d+\.\s*(.+?)(?:\n|$)', context)
        items.extend(numbered)
        
        # Find bullet points
        bullets = re.findall(r'[•\-\*]\s*(.+?)(?:\n|$)', context)
        items.extend(bullets)
        
        # Find comma-separated items
        if not items and question.focus:
            # Look for "X, Y, and Z" patterns
            focus_pattern = re.escape(question.focus.lower())
            match = re.search(f'{focus_pattern}.*?:\s*(.+?)\.', context.lower())
            if match:
                list_text = match.group(1)
                items = [item.strip() for item in re.split(r',\s*(?:and\s+)?', list_text)]
        
        if items:
            answer_text = "The following were found:\n" + "\n".join(f"• {item}" for item in items[:10])
            confidence = 0.7
            evidence = items[:5]
        else:
            answer_text = "I couldn't find a clear list."
            confidence = 0.2
            evidence = []
        
        return Answer(
            text=answer_text,
            confidence=confidence,
            evidence=evidence,
            sources=sources,
            question_type=question.type
        )
    
    def _extract_general(
        self,
        question: Question,
        context: str,
        sources: List[Dict]
    ) -> Answer:
        """Extract general answer"""
        # Return most relevant paragraph
        paragraphs = context.split('\n\n')
        
        if paragraphs:
            answer_text = paragraphs[0]
            confidence = 0.6
            evidence = paragraphs[:2]
        else:
            answer_text = "No clear answer found."
            confidence = 0.0
            evidence = []
        
        return Answer(
            text=answer_text,
            confidence=confidence,
            evidence=evidence,
            sources=sources,
            question_type=question.type
        )


class QuestionAnsweringSystem:
    """
    Complete Q&A system
    
    Pipeline:
    1. Analyze question
    2. Retrieve relevant context (via RAG)
    3. Extract answer
    4. Validate and score confidence
    """
    
    def __init__(self, rag_pipeline=None):
        """
        Initialize Q&A system
        
        Args:
            rag_pipeline: RAG pipeline for retrieval
        """
        self.analyzer = QuestionAnalyzer()
        self.extractor = AnswerExtractor(rag_pipeline)
        self.rag_pipeline = rag_pipeline
        
        print("❓ Question Answering System initialized")
    
    async def answer(self, question_text: str) -> Answer:
        """
        Answer a question
        
        Args:
            question_text: Question to answer
        
        Returns:
            Answer with confidence
        """
        print(f"\n❓ Question: {question_text}")
        
        # Step 1: Analyze question
        question = self.analyzer.analyze(question_text)
        print(f"   Type: {question.type.value}")
        print(f"   Focus: {question.focus}")
        print(f"   Keywords: {', '.join(question.keywords[:5])}")
        
        # Step 2: Retrieve context via RAG
        if self.rag_pipeline:
            print("\n🔍 Retrieving context...")
            rag_response = await self.rag_pipeline.query(question_text, top_k=5)
            
            context = "\n\n".join([source['content'] for source in rag_response.sources])
            sources = rag_response.sources
        else:
            print("⚠️  No RAG pipeline configured")
            context = ""
            sources = []
        
        # Step 3: Extract answer
        print("\n💡 Extracting answer...")
        answer = await self.extractor.extract_answer(question, context, sources)
        
        print(f"\n✅ Answer (confidence: {answer.confidence:.2%}):")
        print(f"   {answer.text}")
        
        return answer


# Example usage
if __name__ == "__main__":
    import asyncio
    
    print("""
    ╔══════════════════════════════════════════════════╗
    ║        ❓ JARVIS Q&A SYSTEM DEMO ❓             ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    async def test_qa():
        # Create Q&A system
        qa = QuestionAnsweringSystem()
        
        # Test questions
        questions = [
            "What is JARVIS?",
            "Who created the Arc Reactor?",
            "When was Iron Man first released?",
            "Is Tony Stark a genius?",
            "How does the Arc Reactor work?",
            "List all Iron Man suits"
        ]
        
        print("\n🧪 Testing Question Analysis:\n")
        for q in questions:
            parsed = qa.analyzer.analyze(q)
            print(f"Q: {q}")
            print(f"   Type: {parsed.type.value}")
            print(f"   Focus: {parsed.focus}")
            print(f"   Keywords: {', '.join(parsed.keywords[:3])}")
            print()
        
        print("\n✅ Q&A system ready!")
        print("\n💡 To use with RAG:")
        print("   qa = QuestionAnsweringSystem(rag_pipeline)")
        print("   answer = await qa.answer('What is JARVIS?')")
        print("   print(answer.text)")
    
    asyncio.run(test_qa())
