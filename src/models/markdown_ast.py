"""Markdown AST data models."""
from enum import Enum
from typing import List, Optional, Any, Dict, Union
from dataclasses import dataclass, field


class NodeType(str, Enum):
    """Markdown node types."""
    HEADING = "heading"
    PARAGRAPH = "paragraph"
    TABLE = "table"
    LIST = "list"
    LIST_ITEM = "list_item"
    CODE_BLOCK = "code_block"
    BLOCKQUOTE = "blockquote"
    TEXT = "text"
    BOLD = "bold"
    CODE = "code"


@dataclass
class TextNode:
    """Text node with optional formatting."""
    text: str
    bold: bool = False
    code: bool = False


@dataclass
class HeadingNode:
    """Heading node (H1-H6)."""
    level: int
    text: str
    children: List[Any] = field(default_factory=list)


@dataclass
class ParagraphNode:
    """Paragraph node."""
    text: str
    children: List[TextNode] = field(default_factory=list)


@dataclass
class TableNode:
    """Table node."""
    headers: List[str]
    rows: List[List[str]]
    alignment: Optional[List[str]] = None


@dataclass
class ListNode:
    """List node (ordered or unordered)."""
    ordered: bool
    items: List[str] = field(default_factory=list)
    children: List["ListNode"] = field(default_factory=list)


@dataclass
class CodeBlockNode:
    """Code block node."""
    code: str
    language: Optional[str] = None


@dataclass
class BlockquoteNode:
    """Blockquote node."""
    content: str
    children: List[Any] = field(default_factory=list)


@dataclass
class MarkdownAST:
    """Root AST node."""
    children: List[Union[HeadingNode, ParagraphNode, TableNode, ListNode, CodeBlockNode, BlockquoteNode]] = field(default_factory=list)
