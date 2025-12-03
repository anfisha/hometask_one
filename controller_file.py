import view_file
import text_file
from model_file import PhoneBook
from my_exception import IDError


def _validate_user_choice(number: str) -> str:
    if number.isdigit() and 0 < int(number) < len(text_file.main_menu_items):
        return int(number)
    view_file.message(text_file.error_main_menu_item)


def open_choice(phonebook: PhoneBook):
    phonebook.open_file()
    view_file.message(text_file.open_file_successful)
def save_choice(phonebook: PhoneBook):
    phonebook.save_file()
    view_file.message(text_file.save_file_successful)
def show_choice(phonebook: PhoneBook):
    view_file.show_contacts(phonebook.phonebook, text_file.error_empty_phonebook)
def new_choice(phonebook: PhoneBook):
    contact = view_file.input_data(text_file.add_new_contact)
    name = phonebook.add_contact(contact)
    view_file.message(text_file.add_contact_successful.format(name=name))
def find_choice(phonebook: PhoneBook):
    keyword = view_file.input_data(text_file.input_find_keyword)
    result = phonebook.find_contact(keyword)
    view_file.show_contacts(result, text_file.error_result_wasnt_found.format(word=keyword))
def edit_choice(phonebook: PhoneBook):

    id_contact = view_file.input_data(text_file.input_id_edit_contact)
    new_contact = view_file.input_data(text_file.input_edit_contact)
    name6 = phonebook.edit_contact(id_contact, new_contact)
    view_file.message(text_file.edit_contact_successful.format(name=name6))
def delete_choice(phonebook: PhoneBook):
    contact_id = view_file.input_data(text_file.input_id_delete_contact)
    name = phonebook.delete_contact(contact_id)
    view_file.message(text_file.delete_contact_successful.format(name=name))
def exit_app(phonebook: PhoneBook):
    view_file.message(text_file.exit_message)
    exit()




def start_app():
    pb = PhoneBook('book.book')
    while True:
        view_file.show_menu(text_file.main_menu_items)
        user_choice = view_file.input_data(text_file.input_menu_item)
        user_choice = _validate_user_choice(user_choice)
        if user_choice:
            menu_ops = [
                '',
                open_choice,
                save_choice,
                show_choice,
                new_choice,
                find_choice,
                edit_choice,
                delete_choice,
                exit_app,
            ]
            try:
                menu_ops[user_choice](pb)
            except IDError as e:
                    view_file.message(text_file.delete_id_error.format(id=e.id))


