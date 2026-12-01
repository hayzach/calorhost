# CalorHost architecture

## Runtime architecture

```mermaid
flowchart LR
    Browser[Browser<br/>HTML + HTMX + camera scan]
    API[Python<br/>FastAPI]
    Templates[Jinja2 templates<br/>full pages and partials]
    SQLite[(SQLite database)]
    OFF[Open Food Facts<br/>external service]

    Browser -->|GET / form or HTMX request| API
    API --> SQLite
    API -->|text/barcode search and product data| OFF
    OFF -->|normalized product data| API
    API --> Templates
    Templates -->|HTML page or fragment| API
```

## Post-MVP

1. Choose a deployment target (e.g., Docker or a VPS).
2. Add responsive styling with Tailwind CSS. The CLI build and initial theme are
   set up; apply the design system as the responsive screens are implemented.
   - Consider Alpine.js if client-side interactivity is needed.
3. Add authentication and support for multiple users.
