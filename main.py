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
        else:
            text_hello.value = "Введи имя"
            text_hello.color = ft.Colors.RED

    name_input = ft.TextField(on_submit=on_button_click)
    button_elevated = ft.ElevatedButton(
        "send", icon=ft.Icons.SEND, on_click=on_button_click
    )

    def clear_history(_):
        greeting_history.clear()
        history_text.value = "История приветсвий:"

    clear_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)

    page.add(text_hello, name_input, button_elevated, clear_button, history_text)


ft.run(min_page)
