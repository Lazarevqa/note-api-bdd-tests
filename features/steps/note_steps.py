import requests
from behave import given, when, then
from utils.api_client import APIClient
from utils.note_factory import NoteFactory

api = APIClient()
factory = NoteFactory()

@given('сервер запущен и доступен')
def step_server_running(context):
    try:
        resp = requests.get(f"{api.base_url}/notes")
        assert resp.status_code in [200, 404]
    except Exception:
        raise AssertionError("Сервер не доступен")

@given('все заметки удалены (чистое состояние)')
def step_clear_all_notes(context):
    api.delete_all_notes()

@when('я создаю заметку с заголовком "{title}" и текстом "{content}"')
def step_create_note_with_title_content(context, title, content):
    note = factory.create_note(title, content)
    context.response = api.create_note(note)
    if context.response.status_code == 200:
        context.created_note_id = context.response.json()['id']

@when('я создаю заметку с пустым заголовком')
def step_create_empty_title(context):
    note = factory.create_empty_title_note()
    context.response = api.create_note(note)

@when('я создаю заметку с пустым содержимым')
def step_create_empty_content(context):
    note = factory.create_empty_content_note()
    context.response = api.create_note(note)

@when('я создаю заметку без поля "content"')
def step_create_missing_content(context):
    note = factory.create_missing_fields_note()
    context.response = api.create_note(note)

@when('я запрашиваю список всех заметок')
def step_get_all_notes(context):
    context.response = api.get_notes()

@then('ответ содержит пустой список')
def step_response_empty_list(context):
    assert context.response.json() == []

@then('ответ содержит непустой список')
def step_response_nonempty_list(context):
    assert len(context.response.json()) > 0

@then('в списке присутствует заметка с заголовком "{title}"')
def step_list_contains_title(context, title):
    notes = context.response.json()
    titles = [n['title'] for n in notes]
    assert title in titles, f"Заголовок '{title}' не найден в списке"

@when('я запрашиваю заметку с id этой заметки')
def step_get_note_by_saved_id(context):
    assert hasattr(context, 'created_note_id'), "Нет сохранённого id заметки"
    context.response = api.get_note(context.created_note_id)

@when('я запрашиваю заметку с id = {id}')
def step_get_note_by_id(context, id):
    context.response = api.get_note(int(id))

@then('тело ответа содержит заголовок "{title}" и текст "{content}"')
def step_response_has_title_and_content(context, title, content):
    data = context.response.json()
    assert data['title'] == title, f"Ожидался заголовок '{title}', получен '{data['title']}'"
    assert data['content'] == content, f"Ожидался текст '{content}', получен '{data['content']}'"

@when('я обновляю заметку с id этой заметки, задавая новый заголовок "{title}" и текст "{content}"')
def step_update_saved_note(context, title, content):
    note = factory.create_note(title, content)
    context.response = api.update_note(context.created_note_id, note)

@when('я обновляю заметку с id = {id}, задавая заголовок "{title}" и текст "{content}"')
def step_update_note_by_id(context, id, title, content):
    note = factory.create_note(title, content)
    context.response = api.update_note(int(id), note)

@then('сообщение об ошибке содержит "{text}"')
def step_error_message_contains(context, text):
    error_data = context.response.json()
    # FastAPI возвращает ошибки в поле "detail" или в виде списка
    if isinstance(error_data, dict):
        error_str = str(error_data)
    else:
        error_str = str(error_data)
    assert text.lower() in error_str.lower(), \
        f"Ожидалось '{text}' в сообщении ошибки, получено '{error_str}'"

@then('при повторном получении заметки заголовок равен "{title}"')
def step_check_updated_title(context, title):
    resp = api.get_note(context.created_note_id)
    assert resp.json()['title'] == title, f"Заголовок не обновился: {resp.json()['title']}"

@then('при повторном получении заметки текст равен "{content}"')
def step_check_updated_content(context, content):
    resp = api.get_note(context.created_note_id)
    assert resp.json()['content'] == content, f"Текст не обновился: {resp.json()['content']}"

@when('я удаляю заметку с id этой заметки')
def step_delete_saved_note(context):
    context.response = api.delete_note(context.created_note_id)

@when('я удаляю заметку с id = {id}')
def step_delete_note_by_id(context, id):
    context.response = api.delete_note(int(id))

@then('при попытке получить заметку с этим id возвращается ошибка 404')
def step_get_deleted_note_fails(context):
    resp = api.get_note(context.created_note_id)
    assert resp.status_code == 404, f"Ожидался 404, получен {resp.status_code}"

@then('статус ответа должен быть {status}')
def step_check_status(context, status):
    assert context.response.status_code == int(status), \
        f"Ожидался статус {status}, получен {context.response.status_code}"

@then('в ответе присутствует поле "id"')
def step_response_has_id(context):
    assert 'id' in context.response.json(), "Поле id отсутствует"

@then('заметка с полученным id существует')
def step_check_note_exists(context):
    note_id = context.response.json()['id']
    resp = api.get_note(note_id)
    assert resp.status_code == 200, f"Заметка с id {note_id} не найдена"

@given('существует заметка с заголовком "{title}" и текстом "{content}"')
def step_create_note_given(context, title, content):
    note = factory.create_note(title, content)
    resp = api.create_note(note)
    assert resp.status_code == 200, f"Не удалось создать заметку: {resp.status_code}"
    context.created_note_id = resp.json()['id']