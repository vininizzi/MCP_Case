from mcp.server.fastmcp import FastMCP

from tools.temperature import get_temperature
from tools.gpu import get_gpu_status
from tools.tasks import get_tasks

# cria servidor MCP
mcp = FastMCP("Study MCP")


@mcp.tool()
def temperature() -> str:
    """Retorna a temperatura atual do sistema."""
    return get_temperature()


@mcp.tool()
def gpu_status() -> dict:
    """Retorna status simplificado da GPU."""
    return get_gpu_status()


@mcp.tool()
def tasks() -> list:
    """Lista tarefas do usuário."""
    return get_tasks()


if __name__ == "__main__":
    mcp.run()