from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, Field


def _utcnow() -> datetime:
    return datetime.now(UTC)


class CodeBlock(BaseModel):
    language: str
    code: str
    file_path: str | None = None
    start_line: int | None = None
    end_line: int | None = None


class Image(BaseModel):
    url: str
    caption: str = ""
    local_path: str | None = None
    description: str | None = None
    width: int | None = None
    height: int | None = None


class Reference(BaseModel):
    title: str
    url: str
    source_type: str = ""
    authors: list[str] = []
    published_at: datetime | None = None


class Entity(BaseModel):
    name: str
    entity_type: str = ""
    aliases: list[str] = []
    description: str | None = None


class Relationship(BaseModel):
    source: str
    target: str
    relationship_type: str = ""
    description: str | None = None


class KnowledgeObject(BaseModel):
    id: str
    provider: str
    source_url: str
    title: str
    content_markdown: str
    summary: str = ""

    entities: list[Entity] = []
    concepts: list[str] = []
    algorithms: list[str] = []
    frameworks: list[str] = []
    tools: list[str] = []

    code_blocks: list[CodeBlock] = []
    images: list[Image] = []
    diagrams: list[str] = []

    references: list[Reference] = []
    relationships: list[Relationship] = []

    difficulty: str = "intermediate"
    topics: list[str] = []
    prerequisites: list[str] = []

    language: str = "en"
    original_language: str = "en"
    translated: bool = False

    raw_metadata: dict[str, Any] = {}

    created_at: datetime = Field(default_factory=_utcnow)
    fetched_at: datetime = Field(default_factory=_utcnow)
    processed_at: datetime | None = None
