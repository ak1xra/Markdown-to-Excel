"""Agent_Semantic_Resolver: Semantic structure resolver."""
from typing import List, Dict, Any
from src.models.markdown_ast import MarkdownAST, HeadingNode


class SemanticResolver:
    """Semantic resolver agent."""

    def resolve(self, ast: MarkdownAST) -> List[Dict[str, Any]]:
        """Resolve semantic structure from AST.

        Args:
            ast: Markdown AST

        Returns:
            List of semantic units (Sheet candidates)
        """
        sheets: List[Dict[str, Any]] = []
        current_sheet: Dict[str, Any] = {}
        current_section: str = ""

        for child in ast.children:
            if isinstance(child, HeadingNode):
                if child.level == 1:
                    if current_sheet:
                        sheets.append(current_sheet)
                    current_sheet = {
                        "name": child.text,
                        "sections": [],
                        "content": [],
                    }
                    current_section = ""
                elif child.level == 2:
                    if current_sheet:
                        current_section = child.text
                        current_sheet["sections"].append(current_section)
                else:
                    if current_sheet:
                        current_sheet["content"].append(child)
            else:
                if current_sheet:
                    current_sheet["content"].append(child)

        if current_sheet:
            sheets.append(current_sheet)

        if not sheets:
            sheets.append({
                "name": "Sheet1",
                "sections": [],
                "content": list(ast.children),
            })

        return sheets
