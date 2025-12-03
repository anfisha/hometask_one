

def show_menu(menu_items: list[str]):
    for idx, item in enumerate(menu_items):
        print(f"\t{idx}. {item}" if idx else item)


def input_data(msg: str | list[str]) -> str| list[str]:
    if isinstance(msg, str):
        msg = [msg]
    data = []
    for line in msg:
        data.append(input(line))
    return data if len(data) > 1 else data[0]


def message(msg: str):
    print('\n•━──────≪✷≫──────' + '─' * (len(msg) + 2))
    print(f' {msg} ')
    print('•━──────≪✷≫──────' + '─' * (len(msg) + 2))

def show_contacts(phonebook: dict[int, dict[str, str]],msg_error: str):
    # print()
    # for idx, contact in phonebook.items():
    #     print(f'{idx:>3}. {contact['name']:<23}{contact['phone']:<23}{contact['comment']:<23}')
    # print()
    if phonebook:
        for idx, contact in phonebook.items():

            print_contact = (f'║{idx:>3}. {contact['name']:<23}{contact['phone']:<23}{contact['comment']:<23}║')
            print('═' * len(print_contact))
            print(print_contact)
        print('═' * len(print_contact))
    else:
        message(msg_error)

