import pytest
from unittest.mock import patch, MagicMock
from employee_repository import EmployeeRepository


@pytest.fixture
def repo_instance():
    """Provide repository instance for testing."""
    return EmployeeRepository("test_endpoint")


@patch('employee_repository.requests.get')
def test_employee_retrieval_success(mock_request, repo_instance):
    """Verify successful employee data retrieval and sorting."""
    mock_request.return_value = MagicMock(
        status_code=200,
        json=MagicMock(return_value=[
            {"id": 3, "name": "Alice"},
            {"id": 1, "name": "Bob"},
            {"id": 2, "name": "Charlie"}
        ])
    )

    output = repo_instance.get_employees()
    expected_order = [
        {"id": 1, "name": "Bob"},
        {"id": 2, "name": "Charlie"},
        {"id": 3, "name": "Alice"}
    ]

    assert output == expected_order


@patch('employee_repository.requests.get')
def test_id_ordering(mock_request, repo_instance):
    """Ensure employees are sorted numerically by ID."""
    employee_data = [
        {"id": 5}, {"id": 2}, {"id": 7}
    ]

    mock_request.return_value = MagicMock(
        status_code=200,
        json=MagicMock(return_value=employee_data)
    )

    result = repo_instance.get_employees()
    result_ids = [emp['id'] for emp in result]

    assert result_ids == [2, 5, 7]


@patch('employee_repository.requests.get')
def test_error_on_failed_request(mock_request, repo_instance):
    """Verify exception raised on non-200 HTTP responses."""
    mock_response = MagicMock(status_code=404)
    mock_response.raise_for_status.side_effect = Exception("Failed to retrieve employees")
    mock_request.return_value = mock_response

    with pytest.raises(Exception, match="Failed to retrieve employees"):
        repo_instance.get_employees()