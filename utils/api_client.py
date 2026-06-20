import requests
from utils.config import BASE_URL

class APIClient:
    def __init__(self, base_url=None):
        self.base_url = base_url or BASE_URL

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return requests.request(method, url, **kwargs)

    def get_notes(self):
        return self._request('GET', '/notes')

    def create_note(self, note_data):
        return self._request('POST', '/notes', json=note_data)

    def get_note(self, note_id):
        return self._request('GET', f'/notes/{note_id}')

    def update_note(self, note_id, note_data):
        return self._request('PUT', f'/notes/{note_id}', json=note_data)

    def delete_note(self, note_id):
        return self._request('DELETE', f'/notes/{note_id}')

    def delete_all_notes(self):
        notes = self.get_notes().json()
        for note in notes:
            self.delete_note(note['id'])