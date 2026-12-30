from __future__ import annotations

from collections.abc import AsyncGenerator
from typing import TYPE_CHECKING, Any, Generic

from .run_context import ContextWrapper, TContext
from .tool import FunctionTool

if TYPE_CHECKING:
    import mcp


class BaseFunctionToolExecutor(Generic[TContext]):
    def execute(
        self,
        tool: FunctionTool,
        run_context: ContextWrapper[TContext],
        **tool_args,
    ) -> AsyncGenerator[Any | mcp.types.CallToolResult, None]: ...
