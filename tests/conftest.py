"""Pytest configuration for ERP MCP server tests.

Sets required environment variables before any test module imports server.py,
which reads GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET at module level.
"""

import os
from unittest.mock import AsyncMock

import pytest

os.environ.setdefault("GOOGLE_CLIENT_ID", "test-google-client-id")
os.environ.setdefault("GOOGLE_CLIENT_SECRET", "test-google-client-secret")
os.environ.setdefault("MCP_BASE_URL", "http://localhost:8100")
os.environ.setdefault("ERP_API_BASE_URL", "http://127.0.0.1:8000/api/v1")
os.environ.setdefault("ALLOWED_DOMAIN", "arbisoft.com")


def configure_mock_erp(client: AsyncMock) -> AsyncMock:
    """Populate the default AsyncMock ERP client used by server tests."""
    client.exchange_google_token.return_value = ("erp-token-abc", "user@arbisoft.com")
    client.get_active_projects.return_value = {"status": "success", "data": []}
    client.get_log_labels.return_value = {"status": "success", "data": []}
    client.get_week_logs.return_value = {"status": "success", "data": []}
    client.get_day_logs.return_value = {"status": "success", "data": []}
    client.get_logs_for_date_range.return_value = {"status": "success", "data": []}
    client.get_month_logs.return_value = {"status": "success", "data": []}
    client.create_or_update_log.return_value = {"status": "success"}
    client.delete_log.return_value = {"status": "success"}
    client.complete_week_log.return_value = {"status": "success"}
    client.fill_logs_for_days.return_value = {"status": "success", "created": 5}
    client.check_person_week_project_exists.return_value = {"status": "success", "exists": True}
    client.list_team_timelogs.return_value = {
        "status": "success",
        "team": "Fitnescity",
        "team_id": 1892,
        "month": "2026-08",
        "working_days": 21,
        "weeks": [
            {
                "week_starting": "2026-08-03",
                "incomplete_ids": [9001],
                "is_approved": False,
            }
        ],
        "people": [
            {
                "person_id": 1452,
                "name": "Alex Doe",
                "subteams": [
                    {
                        "subteam_id": 1953,
                        "subteam_name": "Fitnescity Core",
                        "row_id": 9001,
                        "row_ids": [9001],
                    }
                ],
                "team_hours": 10.0,
                "total_hours": 10.0,
                "weeks": [
                    {
                        "week_starting": "2026-08-03",
                        "logged_time": 10.0,
                        "is_completed": False,
                    }
                ],
                "is_completed": False,
                "leaves": [],
            }
        ],
        "incomplete_people": [1452],
    }
    client.send_team_logs_reminder.return_value = {"status": "success", "message": "sent"}
    client.approve_team_logs.return_value = {"status": "success", "approved": True}
    client.resolve_project_id.return_value = 42
    client.resolve_label_id.return_value = 7
    client.close.return_value = None
    return client


@pytest.fixture
def mock_erp() -> AsyncMock:
    """Return a fully mocked ERP client for server tests."""
    return configure_mock_erp(AsyncMock())
