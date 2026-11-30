import os
import httpx
from mcp.server.fastmcp import FastMCP

PORT = int(os.environ.get("PORT", "10000"))

mcp = FastMCP(
    "Bot Fiscal Reforma Tributaria",
    instructions=(
        "Assistente documental especializado em Reforma Tributaria brasileira. "
        "Sempre consulte a ferramenta consultarBaseReformaTributaria antes "
        "de responder perguntas tributarias. Não invente fundamentos legais."
    ),
    host="0.0.0.0",
    port=PORT,
)

REST_URL = os.getenv(
    "REST_URL",
    "https://bot-fiscal-reforma-tributaria.onrender.com/consultarBaseReformaTributaria"
)

PROXY_KEY = os.getenv("PROXY_KEY", "")


@mcp.tool()
async def consultarBaseReformaTributaria(
    query: str,
    max_num_results: int = 8,
    rewrite_query: bool = True,
) -> str:
    """
    Consulta a base documental interna sobre Reforma Tributária.
    """

    headers = {}

    if PROXY_KEY:
        headers["X-Proxy-Key"] = PROXY_KEY

    payload = {
        "query": query,
        "max_num_results": max_num_results,
        "rewrite_query": rewrite_query,
    }

    try:
        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.post(
                REST_URL,
                json=payload,
                headers=headers,
            )

            response.raise_for_status()
            return response.text

    except Exception as e:
        return (
            "ERRO NA CONSULTA DOCUMENTAL. "
            "Não foi possível consultar a base. "
            f"Detalhes técnicos: {str(e)}"
        )


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
