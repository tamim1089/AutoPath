"""Tests for core schemas and KnowledgeObject model."""

from datetime import datetime

import pytest
from pydantic import ValidationError

from core.schemas import CodeBlock, Entity, Image, KnowledgeObject, Reference, Relationship


class TestKnowledgeObject:
    def test_minimal_creation(self):
        ko = KnowledgeObject(
            id="test-1",
            provider="test",
            source_url="https://example.com",
            title="Test",
            content_markdown="# Hello",
        )
        assert ko.id == "test-1"
        assert ko.provider == "test"
        assert len(ko.entities) == 0
        assert ko.fetched_at is not None

    def test_full_creation(self):
        ko = KnowledgeObject(
            id="test-2",
            provider="github",
            source_url="https://github.com/test/repo",
            title="Test Repo",
            content_markdown="# README\n\nSome content",
            summary="A test repository",
            entities=[
                Entity(name="Python", entity_type="language"),
                Entity(name="FastAPI", entity_type="framework"),
            ],
            concepts=["async", "web"],
            algorithms=["quicksort"],
            frameworks=["FastAPI"],
            tools=["docker"],
            code_blocks=[
                CodeBlock(language="python", code='print("hello")'),
            ],
            images=[
                Image(url="https://example.com/img.png", caption="Screenshot"),
            ],
            diagrams=["flowchart"],
            references=[
                Reference(title="Docs", url="https://docs.example.com", source_type="doc"),
            ],
            relationships=[
                Relationship(source="Python", target="FastAPI", relationship_type="depends_on"),
            ],
            difficulty="intermediate",
            topics=["web", "backend"],
            prerequisites=["basic python"],
            language="en",
            original_language="en",
            translated=False,
        )
        assert len(ko.entities) == 2
        assert ko.difficulty == "intermediate"
        assert len(ko.relationships) == 1

    def test_default_difficulty(self):
        ko = KnowledgeObject(
            id="test-3",
            provider="test",
            source_url="https://example.com",
            title="Test",
            content_markdown="# Hello",
        )
        assert ko.difficulty == "intermediate"

    def test_invalid_missing_required(self):
        with pytest.raises(ValidationError):
            KnowledgeObject()

    def test_serialization_roundtrip(self):
        ko = KnowledgeObject(
            id="test-4",
            provider="test",
            source_url="https://example.com",
            title="Roundtrip",
            content_markdown="# Roundtrip Test",
            entities=[Entity(name="Docker", entity_type="tool")],
            fetched_at=datetime(2026, 1, 1, 0, 0, 0),
        )
        data = ko.model_dump()
        restored = KnowledgeObject.model_validate(data)
        assert restored.id == "test-4"
        assert restored.provider == "test"
        assert restored.entities[0].name == "Docker"
        assert restored.fetched_at == datetime(2026, 1, 1, 0, 0, 0)


class TestEntity:
    def test_entity_creation(self):
        e = Entity(name="Linux", entity_type="os")
        assert e.name == "Linux"
        assert e.entity_type == "os"

    def test_entity_defaults(self):
        e = Entity(name="Python")
        assert e.entity_type == ""
        assert e.aliases == []


class TestRelationship:
    def test_relationship_creation(self):
        r = Relationship(
            source="Python",
            target="NumPy",
            relationship_type="depends_on",
        )
        assert r.source == "Python"
        assert r.target == "NumPy"
        assert r.relationship_type == "depends_on"
