# Full-Stack Task Orchestrator

A robust task management system built with a decoupled architecture, focusing on type safety and automated quality assurance.

## Tech Stack
- **Backend:** Django, Django Rest Framework (DRF), PostgreSQL
- **Auth:** JWT (JSON Web Tokens)
- **Frontend:** Next.js 14, TypeScript, Tailwind CSS
- **Testing:** Playwright (E2E), Pytest (Backend)

## Key Engineering Solutions
- **Data Isolation:** Implemented custom querysets in DRF to ensure users only access their own PostgreSQL records.
- **Type Safety:** Utilized TypeScript interfaces to eliminate runtime errors and handle asynchronous API responses gracefully.
- **Automated QA:** Developed a Playwright suite to validate the critical authentication and data-fetching path.

## Getting Started
1. `cd backend && python manage.py runserver`
2. `cd frontend && npm run dev`
3. `npx playwright test`