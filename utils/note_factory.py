import random
import string

class NoteFactory:
    @staticmethod
    def create_note(title=None, content=None):
        if title is None:
            title = ''.join(random.choices(string.ascii_letters, k=10))
        if content is None:
            content = ''.join(random.choices(string.ascii_letters + string.digits, k=30))
        return {"title": title, "content": content}

    @staticmethod
    def create_empty_title_note():
        return {"title": "", "content": "some content"}

    @staticmethod
    def create_empty_content_note():
        return {"title": "some title", "content": ""}

    @staticmethod
    def create_missing_fields_note():
        return {"title": "only title"}