from utils.api_client import APIClient

def before_scenario(context, scenario):
    api = APIClient()
    api.delete_all_notes()