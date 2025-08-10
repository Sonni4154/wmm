# Agents Reference for WeMakeMarin

This file guides code generation (via Codex) for each integration agent in the WeMakeMarin backend and frontend system.

| Agent                 | File Path                                 | Responsibilities                                                                                                                      |
|-----------------------|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **QuickBooksAgent**   | `app/agents/quickbooks_agent.py`          | OAuth flow, token refresh, webhook processing, synchronize Customers, Invoices, Estimates with DB and QuickBooks.                     |
| **JotFormAgent**      | `app/agents/jotform_agent.py`             | Poll or webhook for Hours & Materials submissions, map fields to models, create/update customer entries and invoices in QuickBooks. |
| **JibbleAgent**       | `app/agents/jibble_agent.py`              | Authenticate via Jibble API, clock-in/clock-out endpoints, fetch & calculate employee hours, sync timesheets to DB.                 |
| **AuthAgent**         | `app/agents/auth_agent.py`                | Employee login/logout, session or JWT management, role-based access control for frontend and API.                                      |
| **NotesAgent**        | `app/agents/notes_agent.py`               | CRUD for notes, sharing/unsharing with users and office, permission checks, collaborative editing workflow.                            |
| **GoogleCalendarAgent** | `app/agents/google_calendar_agent.py`   | CRUD calendar events across multiple Google Calendars, display merged calendar in frontend.                                           |
| **GoogleDriveAgent**  | `app/agents/google_drive_agent.py`        | Upload/download before/after photos and reports, manage Drive folder hierarchy per job/customer.                                        |
| **GoogleSheetsAgent** | `app/agents/google_sheets_agent.py`       | Read/write pricing, inventory, and service lists in Sheets, update master data dynamically.                                           |
| **GoogleVoiceAgent**  | `app/agents/google_voice_agent.py`        | Send/receive SMS notifications, integrate with NotificationAgent, log message metadata.                                                |
| **NotificationAgent** | `app/agents/notification_agent.py`        | Dispatch email and SMS via SMTP, Twilio or GoogleVoice; template rendering; retry/backoff logic.                                      |
| **SyncSchedulerAgent**| `app/agents/sync_scheduler_agent.py`      | Schedule periodic syncs (QuickBooks, JotForm, Jibble); implement exponential backoff and alerting for failures.                    |
| **FrontendAgent**     | `app/agents/frontend_agent.py`            | Scaffold and maintain frontend routes, UI components, navigation (Notes, Jibble, Calendar), integrate with API endpoints.            |