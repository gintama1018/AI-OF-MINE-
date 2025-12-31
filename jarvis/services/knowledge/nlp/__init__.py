"""NLP (Natural Language Processing) module"""
from .ner import (
    NERPipeline,
    NamedEntityRecognizer,
    EntityLinker,
    CoreferenceResolver,
    Entity,
    LinkedEntity,
    EntityCategory
)

__all__ = [
    'NERPipeline',
    'NamedEntityRecognizer',
    'EntityLinker',
    'CoreferenceResolver',
    'Entity',
    'LinkedEntity',
    'EntityCategory'
]
