"""Agent_Table_Normalizer: Table data normalizer."""
from typing import List, Optional, Any
import pandas as pd
from src.models.markdown_ast import TableNode


class TableNormalizer:
    """Table normalizer agent."""

    def normalize(self, table_node: TableNode) -> pd.DataFrame:
        """Normalize table node to DataFrame.

        Args:
            table_node: Table node

        Returns:
            Normalized DataFrame
        """
        if not table_node.headers:
            return pd.DataFrame()

        data: List[List[Any]] = [table_node.headers]
        data.extend(table_node.rows)

        df = pd.DataFrame(data[1:], columns=data[0])

        df = self._infer_types(df)

        return df

    def _infer_types(self, df: pd.DataFrame) -> pd.DataFrame:
        """Infer data types.

        Args:
            df: DataFrame

        Returns:
            DataFrame with inferred types
        """
        for col in df.columns:
            try:
                df[col] = pd.to_numeric(df[col], errors="ignore")
            except Exception:
                pass

            try:
                df[col] = pd.to_datetime(df[col], errors="ignore")
            except Exception:
                pass

        return df
