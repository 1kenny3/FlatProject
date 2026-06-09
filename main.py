import flet as ft
from datetime import datetime


def min_page(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT
    page.title = "Мое приложение"

    text_hello = ft.Text(value="Дарова")
    greeting_history = []
    history_text = ft.Text(value="История приветсвий:")

    def on_button_click(_):
        if name_input.value:
            name = name_input.value.strip()
            now = datetime.now()
            formatted_time = now.strftime("%Y:%m:%d - %H:%M:%S")
            text_hello.value = f"{formatted_time} Дарова {name}"
            name_input.value = None
            text_hello.color = None
            greeting_history.append(name)
            history_text.value = "История приветсвий:\n" + "\n".join(greeting_history)
            history_text.color = None
        else:
            text_hello.value = "Введи имя"
            text_hello.color = ft.Colors.RED

    name_input = ft.TextField(
        label="Введи имя", on_submit=on_button_click, autofocus=True
    )
    button_elevated = ft.ElevatedButton(
        "send", icon=ft.Icons.SEND, on_click=on_button_click
    )

    def clear_history(_):
        greeting_history.clear()
        history_text.value = "История приветсвий:"

    clear_button = ft.ElevatedButton(
        "Удалить историю", icon=ft.Icons.DELETE, on_click=clear_history
    )

    def delete_last(_):
        if greeting_history:
            greeting_history.pop()
            history_text.value = "История приветсвий:\n" + "\n".join(greeting_history)
            history_text.color = None
        else:
            history_text.value = "Удалять нечего"
            history_text.color = ft.Colors.RED

    delete_button = ft.ElevatedButton(
        "Удалить последнее", icon=ft.Icons.DELETE, on_click=delete_last
    )

    def sorted_click(_):
        if greeting_history:
            greeting_history.sort()
            history_text.value = "История приветсвий:\n" + "\n".join(greeting_history)
        else:
            history_text.value = "Сортировать нечего"
            history_text.color = ft.Colors.RED

    sorted_button = ft.ElevatedButton(
        "Сортировать по алфавиту", icon=ft.Icons.SORT, on_click=sorted_click
    )
    input_row = ft.Row([name_input, button_elevated])
    page.add(
        text_hello,
        input_row,
        history_text,
        sorted_button,
        delete_button,
        clear_button,
    )


ft.run(min_page)
