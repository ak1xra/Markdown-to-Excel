"""Agent_MD_Parser: Markdown AST parser."""
from typing import List, Optional, Any
from markdown_it import MarkdownIt

from src.models.markdown_ast import (
    MarkdownAST,
    HeadingNode,
    ParagraphNode,
    TableNode,
    ListNode,
    CodeBlockNode,
    BlockquoteNode,
    TextNode,
)


class MDParser:
    """Markdown parser agent."""

    def __init__(self) -> None:
        """Initialize parser."""
        self.md = MarkdownIt()

    def parse(self, markdown_source: str) -> MarkdownAST:
        """Parse Markdown source into AST.

        Args:
            markdown_source: Markdown text

        Returns:
            MarkdownAST: Parsed AST
        """
        tokens = self.md.parse(markdown_source)
        ast = MarkdownAST()
        ast.children = self._process_tokens(tokens)
        return ast

    def _process_tokens(self, tokens: List[Any]) -> List:
        """Process tokens.

        Args:
            tokens: Markdown tokens

        Returns:
            List of AST nodes
        """
        result: List = []
        i = 0
        while i < len(tokens):
            token = tokens[i]
            if token.type == "heading_open":
                heading, offset = self._process_heading(tokens, i)
                if heading:
                    result.append(heading)
                i += offset
            elif token.type == "paragraph_open":
                paragraph, offset = self._process_paragraph(tokens, i)
                if paragraph:
                    result.append(paragraph)
                i += offset
            elif token.type == "table_open":
                table, offset = self._process_table(tokens, i)
                if table:
                    result.append(table)
                i += offset
            elif token.type in ("bullet_list_open", "ordered_list_open"):
                list_node, offset = self._process_list(tokens, i)
                if list_node:
                    result.append(list_node)
                i += offset
            elif token.type == "fence":
                code_block = self._process_code_block(token)
                if code_block:
                    result.append(code_block)
                i += 1
            elif token.type == "blockquote_open":
                blockquote, offset = self._process_blockquote(tokens, i)
                if blockquote:
                    result.append(blockquote)
                i += offset
            else:
                i += 1
        return result

    def _process_heading(self, tokens: List[Any], start: int) -> tuple[Optional[HeadingNode], int]:
        """Process heading tokens.

        Args:
            tokens: Token list
            start: Start index

        Returns:
            Tuple of (HeadingNode or None, offset)
        """
        if start >= len(tokens):
            return None, 1
        open_token = tokens[start]
        level = int(open_token.tag[1]) if open_token.tag.startswith("h") else 1
        text = self._extract_text_from_tokens(tokens, start + 1)
        if not text:
            return None, 1
        heading = HeadingNode(level=level, text=text)
        heading.children = self._process_tokens(tokens[start + 1:])
        close_idx = self._find_close_token(tokens, start, "heading_close")
        offset = close_idx - start + 1 if close_idx > start else 1
        return heading, offset

    def _process_paragraph(self, tokens: List[Any], start: int) -> tuple[Optional[ParagraphNode], int]:
        """Process paragraph tokens.

        Args:
            tokens: Token list
            start: Start index

        Returns:
            Tuple of (ParagraphNode or None, offset)
        """
        if start >= len(tokens):
            return None, 1
        text = self._extract_text_from_tokens(tokens, start + 1)
        children = self._extract_inline_nodes(tokens, start + 1)
        if not text:
            return None, 1
        paragraph = ParagraphNode(text=text, children=children)
        close_idx = self._find_close_token(tokens, start, "paragraph_close")
        offset = close_idx - start + 1 if close_idx > start else 1
        return paragraph, offset

    def _process_table(self, tokens: List[Any], start: int) -> tuple[Optional[TableNode], int]:
        """Process table tokens.

        Args:
            tokens: Token list
            start: Start index

        Returns:
            Tuple of (TableNode or None, offset)
        """
        if start >= len(tokens):
            return None, 1
        headers: List[str] = []
        rows: List[List[str]] = []
        i = start + 1
        while i < len(tokens):
            token = tokens[i]
            if token.type == "thead_open":
                i += 1
                continue
            elif token.type == "tr_open":
                if not headers:
                    headers = self._extract_row_cells(tokens, i)
                else:
                    cells = self._extract_row_cells(tokens, i)
                    if cells:
                        rows.append(cells)
                i = self._find_close_token(tokens, i, "tr_close") + 1
            elif token.type == "tbody_open":
                i += 1
            elif token.type == "table_close":
                break
            else:
                i += 1
        if not headers:
            return None, 1
        offset = i - start + 1 if i > start else 1
        return TableNode(headers=headers, rows=rows), offset

    def _extract_row_cells(self, tokens: List[Any], row_start: int) -> List[str]:
        """Extract cell values from table row.

        Args:
            tokens: Token list
            row_start: Row start index

        Returns:
            List of cell values
        """
        cells: List[str] = []
        i = row_start + 1
        while i < len(tokens):
            token = tokens[i]
            if token.type in ("th_open", "td_open"):
                cell_text = self._extract_text_from_tokens(tokens, i + 1)
                cells.append(cell_text)
                i = self._find_close_token(tokens, i, token.type.replace("_open", "_close")) + 1
            elif token.type == "tr_close":
                break
            else:
                i += 1
        return cells

    def _process_list(self, tokens: List[Any], start: int) -> tuple[Optional[ListNode], int]:
        """Process list tokens.

        Args:
            tokens: Token list
            start: Start index

        Returns:
            Tuple of (ListNode or None, offset)
        """
        if start >= len(tokens):
            return None, 1
        ordered = tokens[start].type == "ordered_list_open"
        items: List[str] = []
        i = start + 1
        while i < len(tokens):
            token = tokens[i]
            if token.type == "list_item_open":
                item_text = self._extract_text_from_tokens(tokens, i + 1)
                if item_text:
                    items.append(item_text)
                i = self._find_close_token(tokens, i, "list_item_close") + 1
            elif token.type in ("bullet_list_close", "ordered_list_close"):
                break
            else:
                i += 1
        if not items:
            return None, 1
        offset = i - start + 1 if i > start else 1
        return ListNode(ordered=ordered, items=items), offset

    def _process_code_block(self, token: Any) -> Optional[CodeBlockNode]:
        """Process code block token.

        Args:
            token: Code block token

        Returns:
            CodeBlockNode or None
        """
        content = token.content if hasattr(token, "content") else ""
        if not content:
            return None
        info = token.info if hasattr(token, "info") else None
        language = info.split()[0] if info else None
        return CodeBlockNode(code=content, language=language)

    def _process_blockquote(self, tokens: List[Any], start: int) -> tuple[Optional[BlockquoteNode], int]:
        """Process blockquote tokens.

        Args:
            tokens: Token list
            start: Start index

        Returns:
            Tuple of (BlockquoteNode or None, offset)
        """
        if start >= len(tokens):
            return None, 1
        content = self._extract_text_from_tokens(tokens, start + 1)
        if not content:
            return None, 1
        blockquote = BlockquoteNode(content=content)
        close_idx = self._find_close_token(tokens, start, "blockquote_close")
        offset = close_idx - start + 1 if close_idx > start else 1
        return blockquote, offset

    def _extract_text_from_tokens(self, tokens: List[Any], start: int) -> str:
        """Extract text from tokens.

        Args:
            tokens: Token list
            start: Start index

        Returns:
            Extracted text
        """
        text_parts: List[str] = []
        i = start
        while i < len(tokens):
            token = tokens[i]
            if token.type == "text":
                text_parts.append(token.content if hasattr(token, "content") else "")
            elif token.type == "inline":
                if hasattr(token, "children"):
                    for child in token.children:
                        if child.type == "text":
                            text_parts.append(child.content if hasattr(child, "content") else "")
            elif token.type in ("paragraph_close", "heading_close", "blockquote_close", "list_item_close"):
                break
            i += 1
        return "".join(text_parts)

    def _extract_inline_nodes(self, tokens: List[Any], start: int) -> List[TextNode]:
        """Extract inline nodes.

        Args:
            tokens: Token list
            start: Start index

        Returns:
            List of TextNode
        """
        result: List[TextNode] = []
        i = start
        while i < len(tokens):
            token = tokens[i]
            if token.type == "inline" and hasattr(token, "children"):
                for child in token.children:
                    if child.type == "text":
                        result.append(TextNode(text=child.content if hasattr(child, "content") else ""))
                    elif child.type == "strong_open":
                        text_parts: List[str] = []
                        j = i + 1
                        while j < len(tokens) and tokens[j].type != "strong_close":
                            if tokens[j].type == "text":
                                text_parts.append(tokens[j].content if hasattr(tokens[j], "content") else "")
                            j += 1
                        if text_parts:
                            result.append(TextNode(text="".join(text_parts), bold=True))
                    elif child.type == "code_inline":
                        result.append(TextNode(text=child.content if hasattr(child, "content") else "", code=True))
            elif token.type == "paragraph_close":
                break
            i += 1
        return result

    def _find_close_token(self, tokens: List[Any], start: int, close_type: str) -> int:
        """Find closing token.

        Args:
            tokens: Token list
            start: Start index
            close_type: Closing token type

        Returns:
            Index of closing token, or start if not found
        """
        for i in range(start + 1, len(tokens)):
            if tokens[i].type == close_type:
                return i
        return start
