# mcp-kilohinta

A zero-dependency [Model Context Protocol](https://modelcontextprotocol.io) (MCP) stdio server for **kilohinta** — price-per-kilogram (€/kg) calculations. Compare coffee and grocery offers fairly, whatever the package size.

By [Kahvi Tarjous](https://kahvitarjous.com) · Support: support@kahvitarjous.com

## Tools

- `calculate_kilohinta` — EUR/kg from `price_eur`, `weight_grams` and optional `quantity`.
- `compare_offers` — rank a list of offers (`name`, `price_eur`, `weight_grams`, optional `quantity`) by EUR/kg, cheapest first.
- `price_for_weight` — cost of `weight_grams` at a known `eur_per_kg`.

## Run

Requires Python 3.10+. No dependencies, no API keys.

    python3 server.py

## MCP client configuration

    {
      "mcpServers": {
        "kilohinta": {
          "command": "python3",
          "args": ["/path/to/mcp-kilohinta/server.py"]
        }
      }
    }

Or with Docker:

    docker build -t mcp-kilohinta . && docker run -i --rm mcp-kilohinta

## Example

A 500 g coffee bag for €7.49 is €14.98/kg; two 450 g bags for €12.99 total €14.43/kg — the multipack wins. Ask your MCP client to `compare_offers` to check.

## License

MIT
