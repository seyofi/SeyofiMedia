# 01_FILE_PLACEMENT_MAP

The execution package is a seed layer and must be merged into the existing Seyofi Media OS tree.

## Placement
- `docs/architecture/*` → architecture documentation area for the active Seyofi implementation.
- `docs/roadmap/*` → roadmap area.
- `docs/implementation/*` → implementation control area.
- `apps/web/*` → web application.
- `services/intelligence/*` → Intelligence Core service.
- `services/workflow/*` → semantic Workflow Engine.
- `services/mcp/*` → Seyofi MCP boundary.
- `packages/domain/*` → shared domain model.
- `docker-compose.yml` → repository root, only if an equivalent root compose file does not already exist.
- `package.json`, `.gitignore`, `.env.example` → repository root; merge carefully if they already exist.

IMPORTANT:
Do not overwrite the existing project tree blindly. Merge files into the matching directories.
