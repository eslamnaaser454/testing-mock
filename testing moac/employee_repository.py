import requests
from typing import List, Dict, Any
class EmployeeRepository:
    def __init__(self, endpoint: str) -> None:
        self.endpoint = endpoint

    def get_employees(self) -> List[Dict[str, Any]]:

        try:
            resp = requests.get(self.endpoint)
            resp.raise_for_status()
            employees = resp.json()
            return self._sort_by_id(employees)
        except requests.RequestException as err:
            raise Exception("Failed to retrieve employees") from err

    @staticmethod
    def _sort_by_id(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:

        return sorted(items, key=lambda item: item.get('id', 0))