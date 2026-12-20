# SvelteKit frontend

This app imports script JSON, previews localized player sheets, and prepares
print and JSON exports. The server-side translation route calls the Python API.

After initializing the backend from the [project README](../README.md), run these
commands from this directory.

```sh
npm ci
BOTC_BACKEND_URL=http://127.0.0.1:5000/api npm run dev
```

Use `npm run check` for Svelte and TypeScript diagnostics and `npm run build`
to build the Node.js distribution.
