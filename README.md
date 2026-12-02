# Design System MCP

A local Model Context Protocol server exposing an independent demo design system to AI clients. No API keys or company data required.

## Setup

Python 3.10+; create a virtual environment, then install requirements.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python server.py
```

The server uses stdio; launch it from an MCP client using the absolute path to `.venv/bin/python` as command and the absolute path to `server.py` as its argument.

## Tools

- `get_design_tokens(category)` — all tokens or colors, spacing, typography.
- `get_components()` — supported components and variants.
- `validate_design(component, variant, color_token, spacing_token)` — checks membership in the demo registry; does not inspect rendered UI or accessibility.

## Tests

```bash
python -m unittest -v
```

Prototype with synthetic data. No Figma integration or remote hosting yet.

## Additional tools

- `check_contrast(foreground, background)` — calculates WCAG contrast ratio and text contrast thresholds for registered color tokens. This is not a complete accessibility audit.
- `suggest_spacing(pixels)` — recommends the closest registered spacing token.

## Custom design tokens

Copy `tokens.example.json` and customize the colors, spacing and typography objects. Colors must be six-digit hex values; spacing and typography values must be finite nonnegative numbers. All three categories must be nonempty.

```bash
DESIGN_TOKENS_FILE=/absolute/path/to/tokens.json python server.py
```

For an MCP client, set `DESIGN_TOKENS_FILE` in its server environment configuration. Only the operator-selected file is loaded at startup; MCP tools cannot request arbitrary file paths. Without this setting, the built-in demo tokens are used. This is a simple JSON schema, not full DTCG or Figma Variables compatibility.

Automated tests: [GitHub Actions](https://github.com/HayaAbdullahM/design-system-mcp/actions).
