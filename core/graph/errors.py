class GraphError(Exception):
    """Base exception for graph operations."""


class EntityNotFoundError(GraphError):
    """Requested entity does not exist in the graph."""


class RelationshipNotFoundError(GraphError):
    """Requested relationship does not exist in the graph."""
